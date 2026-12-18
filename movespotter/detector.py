# MoveSpotter — ricerca di oggetti in movimento nei video.  Copyright (C) 2026 Andrea Cumini <andrea@osintinfo.net>
"""Rilevamento YOLOv8 e tracciamento con solo onnxruntime + NumPy + OpenCV (niente PyTorch).

- Detector: carica il modello ONNX esportato da ultralytics (uscita [1, 84, N]),
  ridimensiona con bande (letterbox), decodifica i riquadri e applica la NMS per classe.
- Tracker: inseguimento in stile ByteTrack (due passaggi: prima i riquadri sicuri,
  poi quelli deboli, abbinati per sovrapposizione IoU), con identificativi stabili.

Provider di esecuzione: con onnxruntime-directml la GPU funziona su qualsiasi scheda
DirectX 12 (NVIDIA, AMD, Intel, anche integrate); se manca o fallisce si passa alla CPU.
"""

from __future__ import annotations

import ast

import cv2
import numpy as np

COCO_NAMES = [
    "person", "bicycle", "car", "motorcycle", "airplane", "bus", "train", "truck", "boat", "traffic light",
    "fire hydrant", "stop sign", "parking meter", "bench", "bird", "cat", "dog", "horse", "sheep", "cow",
    "elephant", "bear", "zebra", "giraffe", "backpack", "umbrella", "handbag", "tie", "suitcase", "frisbee",
    "skis", "snowboard", "sports ball", "kite", "baseball bat", "baseball glove", "skateboard", "surfboard",
    "tennis racket", "bottle", "wine glass", "cup", "fork", "knife", "spoon", "bowl", "banana", "apple",
    "sandwich", "orange", "broccoli", "carrot", "hot dog", "pizza", "donut", "cake", "chair", "couch",
    "potted plant", "bed", "dining table", "toilet", "tv", "laptop", "mouse", "remote", "keyboard",
    "cell phone", "microwave", "oven", "toaster", "sink", "refrigerator", "book", "clock", "vase",
    "scissors", "teddy bear", "hair drier", "toothbrush",
]

PROVIDERS = {
    "cpu": ["CPUExecutionProvider"],
    "dml": ["DmlExecutionProvider", "CPUExecutionProvider"],
    "cuda": ["CUDAExecutionProvider", "CPUExecutionProvider"],
}


def available_providers() -> set[str]:
    try:
        import onnxruntime as ort

        return set(ort.get_available_providers())
    except ImportError:
        return set()


class Detector:
    """Modello YOLOv8 ONNX. `device`: auto | cpu | dml | cuda."""

    def __init__(self, model_path: str, device: str = "auto") -> None:
        import onnxruntime as ort

        avail = available_providers()
        if device == "auto":
            order = [k for k in ("cuda", "dml") if PROVIDERS[k][0] in avail] + ["cpu"]
        elif PROVIDERS.get(device, ["?"])[0] in avail:
            order = [device, "cpu"]
        else:
            order = ["cpu"]
        options = ort.SessionOptions()
        options.graph_optimization_level = ort.GraphOptimizationLevel.ORT_ENABLE_ALL
        self.session = None
        self.errors: list[str] = []
        for key in order:
            try:
                if key == "dml":
                    # DirectML non supporta l'esecuzione parallela ne' la memoria a pattern
                    options.enable_mem_pattern = False
                    options.execution_mode = ort.ExecutionMode.ORT_SEQUENTIAL
                self.session = ort.InferenceSession(model_path, sess_options=options, providers=PROVIDERS[key])
                break
            except Exception as exc:  # noqa: BLE001 - driver o provider non disponibile: si prova il successivo
                self.errors.append(f"{key}: {exc}")
        if self.session is None:
            raise RuntimeError("Impossibile caricare il modello: " + "; ".join(self.errors))
        self.provider = self.session.get_providers()[0]
        inp = self.session.get_inputs()[0]
        self.input_name = inp.name
        self.size = int(inp.shape[2]) if isinstance(inp.shape[2], int) else 640
        self.names = COCO_NAMES
        try:
            names = self.session.get_modelmeta().custom_metadata_map.get("names")
            if names:
                parsed = ast.literal_eval(names)
                self.names = [parsed[i] for i in sorted(parsed)]
        except (ValueError, SyntaxError, KeyError):
            pass

    def _letterbox(self, frame):
        h, w = frame.shape[:2]
        r = min(self.size / h, self.size / w)
        nw, nh = int(round(w * r)), int(round(h * r))
        img = cv2.resize(frame, (nw, nh), interpolation=cv2.INTER_LINEAR)
        top = (self.size - nh) // 2
        left = (self.size - nw) // 2
        canvas = np.full((self.size, self.size, 3), 114, np.uint8)
        canvas[top:top + nh, left:left + nw] = img
        blob = cv2.dnn.blobFromImage(canvas, 1 / 255.0, swapRB=True)   # NCHW, RGB, float32
        return blob, r, left, top

    def detect(self, frame, conf: float = 0.25, iou: float = 0.45, classes: set[int] | None = None):
        """Riquadri come array (N, 6): x1, y1, x2, y2, confidenza, classe (coordinate del fotogramma)."""
        blob, r, left, top = self._letterbox(frame)
        out = self.session.run(None, {self.input_name: blob})[0][0]   # (4 + classi, N)
        out = out.T
        scores = out[:, 4:]
        cls = scores.argmax(1)
        best = scores[np.arange(len(cls)), cls]
        keep = best >= conf
        if classes is not None:
            keep &= np.isin(cls, list(classes))
        if not keep.any():
            return np.zeros((0, 6), np.float32)
        boxes, best, cls = out[keep, :4], best[keep], cls[keep]
        cx, cy, bw, bh = boxes.T
        x1 = (cx - bw / 2 - left) / r
        y1 = (cy - bh / 2 - top) / r
        x2 = (cx + bw / 2 - left) / r
        y2 = (cy + bh / 2 - top) / r
        h, w = frame.shape[:2]
        xyxy = np.stack([x1.clip(0, w), y1.clip(0, h), x2.clip(0, w), y2.clip(0, h)], 1)
        # NMS per classe: si spostano i riquadri di classi diverse perche' non si sovrappongano
        offset = (cls * 4096.0)[:, None]
        shifted = xyxy + offset
        rects = np.stack([shifted[:, 0], shifted[:, 1], shifted[:, 2] - shifted[:, 0],
                          shifted[:, 3] - shifted[:, 1]], 1)
        idx = cv2.dnn.NMSBoxes(rects.tolist(), best.tolist(), conf, iou)
        idx = np.array(idx).reshape(-1) if len(idx) else np.zeros(0, int)
        return np.concatenate([xyxy[idx], best[idx, None], cls[idx, None]], 1).astype(np.float32)


# ------------------------------------------------------------------ tracciamento

def _iou(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    if len(a) == 0 or len(b) == 0:
        return np.zeros((len(a), len(b)), np.float32)
    x1 = np.maximum(a[:, None, 0], b[None, :, 0])
    y1 = np.maximum(a[:, None, 1], b[None, :, 1])
    x2 = np.minimum(a[:, None, 2], b[None, :, 2])
    y2 = np.minimum(a[:, None, 3], b[None, :, 3])
    inter = np.clip(x2 - x1, 0, None) * np.clip(y2 - y1, 0, None)
    area_a = (a[:, 2] - a[:, 0]) * (a[:, 3] - a[:, 1])
    area_b = (b[:, 2] - b[:, 0]) * (b[:, 3] - b[:, 1])
    return inter / (area_a[:, None] + area_b[None, :] - inter + 1e-6)


def _match(cost_iou: np.ndarray, threshold: float):
    """Abbinamento goloso per IoU decrescente: (coppie, righe libere, colonne libere)."""
    pairs, used_r, used_c = [], set(), set()
    if cost_iou.size:
        order = np.dstack(np.unravel_index(np.argsort(-cost_iou, axis=None), cost_iou.shape))[0]
        for r, c in order:
            if cost_iou[r, c] < threshold:
                break
            if r in used_r or c in used_c:
                continue
            pairs.append((int(r), int(c)))
            used_r.add(r)
            used_c.add(c)
    free_r = [r for r in range(cost_iou.shape[0]) if r not in used_r]
    free_c = [c for c in range(cost_iou.shape[1]) if c not in used_c]
    return pairs, free_r, free_c


# Classi che il modello confonde tra loro sullo stesso oggetto (un furgone che entra
# nell'inquadratura e' spesso "car" e poi "truck"): il tracciato non si spezza.
_GROUPS = ({1, 3}, {2, 5, 7})   # bicicletta/moto; auto/autobus/camion (indici COCO)


def _compatible(a: int, b: int) -> bool:
    return a == b or any(a in g and b in g for g in _GROUPS)


class _Track:
    __slots__ = ("id", "box", "velocity", "score", "cls", "hits", "lost")

    def __init__(self, tid: int, det: np.ndarray) -> None:
        self.id = tid
        self.box = det[:4].copy()
        self.velocity = np.zeros(4, np.float32)
        self.score = float(det[4])
        self.cls = int(det[5])
        self.hits = 1
        self.lost = 0

    def predict(self) -> np.ndarray:
        return self.box + self.velocity * (self.lost + 1)

    def update(self, det: np.ndarray) -> None:
        new = det[:4]
        steps = self.lost + 1
        self.velocity = 0.6 * self.velocity + 0.4 * (new - self.box) / steps
        self.box = new.copy()
        self.score = float(det[4])
        self.cls = int(det[5])
        self.hits += 1
        self.lost = 0


class Tracker:
    """Tracciamento in stile ByteTrack, senza dipendenze oltre NumPy."""

    def __init__(self, high: float = 0.5, low: float = 0.1, new_track: float = 0.6,
                 match_iou: float = 0.3, max_lost: int = 30) -> None:
        self.high, self.low, self.new_track = high, low, new_track
        self.match_iou = match_iou
        self.max_lost = max_lost
        self.tracks: list[_Track] = []
        self._next = 1

    def update(self, dets: np.ndarray) -> list[tuple[int, np.ndarray]]:
        """`dets` (N, 6) del fotogramma; restituisce [(id, riga del riquadro)] dei tracciati visti ora."""
        strong = dets[dets[:, 4] >= self.high] if len(dets) else dets
        weak = dets[(dets[:, 4] >= self.low) & (dets[:, 4] < self.high)] if len(dets) else dets
        predicted = np.array([t.predict() for t in self.tracks], np.float32).reshape(-1, 4)
        out: list[tuple[int, np.ndarray]] = []

        # 1) riquadri sicuri contro tutti i tracciati (stessa classe)
        iou = _iou(predicted, strong[:, :4])
        if iou.size:
            same = np.array([[_compatible(t.cls, int(d[5])) for d in strong] for t in self.tracks])
            iou = np.where(same, iou, 0)
        pairs, free_t, free_d = _match(iou, self.match_iou)
        for ti, di in pairs:
            self.tracks[ti].update(strong[di])
            out.append((self.tracks[ti].id, strong[di]))

        # 2) riquadri deboli contro i tracciati rimasti liberi
        rest = [self.tracks[i] for i in free_t]
        if rest and len(weak):
            iou2 = _iou(np.array([t.predict() for t in rest], np.float32), weak[:, :4])
            pairs2, free2, _ = _match(iou2, 0.5)
            for ti, di in pairs2:
                rest[ti].update(weak[di])
                out.append((rest[ti].id, weak[di]))
            unmatched = [rest[i] for i in free2]
        else:
            unmatched = rest
        for t in unmatched:
            t.lost += 1

        # 3) nuovi tracciati dai riquadri sicuri non abbinati
        for di in free_d:
            if strong[di, 4] >= self.new_track:
                track = _Track(self._next, strong[di])
                self._next += 1
                self.tracks.append(track)
                out.append((track.id, strong[di]))

        self.tracks = [t for t in self.tracks if t.lost <= self.max_lost]
        return out
