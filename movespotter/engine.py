# MoveSpotter — ricerca di oggetti in movimento nei video.  Copyright (C) 2026 Andrea Cumini <andrea@osintinfo.net>
"""Motore dell'analisi: YOLOv8 (ONNX Runtime) + tracciamento, filtri e salvataggio degli spezzoni.

Gira in un thread e comunica con l'interfaccia solo tramite una coda di messaggi:
    ("log", testo)              riga del registro
    ("stats", dict)             avanzamento e contatori
    ("frame", bgr)              fotogramma annotato per l'anteprima
    ("match", dict)             nuovo match (per l'elenco)
    ("alert", testo)            avviso a schermo
    ("done", cartella | None)   fine dell'analisi

onnxruntime si importa solo all'avvio dell'analisi: la finestra si apre anche se manca.
Niente PyTorch ne' ultralytics: il modello e' gia' ONNX.
"""

from __future__ import annotations

import sys
import threading
import time
from collections import Counter, defaultdict, deque
from datetime import datetime
from pathlib import Path

import cv2
import numpy as np

from .i18n import tr


def app_dir() -> Path:
    if getattr(sys, "frozen", False):
        return Path(sys.executable).parent
    return Path(__file__).resolve().parent.parent


MODELS_DIR = app_dir() / "models"

MODELS = {
    "320 (più veloce)": "yolov8m_320.onnx",
    "480 (bilanciato)": "yolov8m_480.onnx",
    "640 (più preciso)": "yolov8m_640.onnx",
}
MODEL_DEFAULT = "640 (più preciso)"

DEVICE_OPTIONS = {
    "Auto": "auto",
    "CPU": "cpu",
    "GPU (DirectML)": "dml",
    "GPU CUDA": "cuda",
}
DEVICE_NOTES = {
    "Auto": "usa la GPU se c'è, altrimenti la CPU",
    "CPU": "esecuzione su processore (più lenta, funziona ovunque)",
    "GPU (DirectML)": "qualsiasi scheda DirectX 12: NVIDIA, AMD, Intel, anche integrate",
    "GPU CUDA": "GPU NVIDIA con CUDA (solo con onnxruntime-gpu)",
}

OBJECTS_IT_TO_EN = {
    "persona": ["person"],
    "auto": ["car"],
    "moto": ["motorcycle", "motorbike"],
    "bicicletta": ["bicycle"],
    "camion / furgone": ["truck"],
    "autobus": ["bus"],
    "cane": ["dog"],
    "gatto": ["cat"],
}
ANY = "qualsiasi"
OBJECTS_IT_LIST = [ANY] + list(OBJECTS_IT_TO_EN.keys())

COLORS = [ANY, "bianco", "nero", "rosso", "blu", "verde", "giallo", "arancio", "grigio", "argento"]
DIRECTIONS = {
    ANY: None,
    "sinistra → destra": "lr",
    "destra → sinistra": "rl",
    "alto → basso": "tb",
    "basso → alto": "bt",
}
SPEEDS = [ANY, "lentamente", "a velocità moderata", "velocemente"]
ZONES = [ANY, "sinistra", "centro", "destra"]

MODE_FILE = "File video"
MODE_DESKTOP = "Desktop (live)"
MODE_AREA = "Desktop (area)"
MODE_RTSP = "Stream RTSP"
SOURCE_MODES = [MODE_FILE, MODE_DESKTOP, MODE_AREA, MODE_RTSP]
RTSP_PORT = 554
STREAM_TIMEOUT = 8.0      # secondi senza fotogrammi prima di riprovare a collegarsi
STREAM_RETRIES = 5        # tentativi di ricollegamento di fila prima di rinunciare

PRESETS = {
    "Veloce": {"step": 3, "conf": 0.40, "desc": "alta velocità, oggetti grandi"},
    "Bilanciato": {"step": 1, "conf": 0.30, "desc": "compromesso (predefinito)"},
    "Accurato": {"step": 1, "conf": 0.20, "desc": "soglia bassa, possibili falsi positivi"},
    "Personalizzato": {"step": None, "conf": None, "desc": "regolazione manuale"},
}
PRESET_LIST = list(PRESETS.keys())


# ----------------------------------------------------------------- utilità

def hms(seconds: float) -> str:
    s = int(seconds)
    return f"{s // 3600:02d}:{(s % 3600) // 60:02d}:{s % 60:02d}"


def match_direction(dx, dy, fw, fh, want):
    if want is None:
        return True
    thr_h = fw * 0.03
    thr_v = fh * 0.03
    if want == "lr":
        return dx > thr_h
    if want == "rl":
        return dx < -thr_h
    if want == "tb":
        return dy > thr_v
    if want == "bt":
        return dy < -thr_v
    return True


def label_matches(label_en, aliases):
    if aliases is None:
        return True
    lbl = (label_en or "").lower().strip()
    return any(a.lower().strip() == lbl for a in aliases)


def virtual_screen() -> tuple[int, int, int, int]:
    """Rettangolo che contiene tutti i monitor: sinistra, alto, larghezza, altezza."""
    try:
        import mss

        with mss.mss() as sct:
            mon = sct.monitors[0]
        return mon["left"], mon["top"], mon["width"], mon["height"]
    except Exception:  # noqa: BLE001
        return 0, 0, 0, 0


def rtsp_url(host: str, port, path: str, user: str = "", password: str = "") -> tuple[str, str]:
    """Indirizzo dello stream e la sua versione da mostrare, con la password nascosta.

    Nel campo host si puo' anche incollare un indirizzo completo (rtsp://...): in quel caso
    porta e flusso si ignorano e le credenziali si aggiungono solo se l'indirizzo non le ha gia'.
    """
    from urllib.parse import quote, urlsplit, urlunsplit

    host, path = host.strip(), path.strip().lstrip("/")
    if "://" in host:
        parts = urlsplit(host)
        netloc = parts.netloc
        if "@" not in netloc:
            creds_host = netloc
        else:
            old_creds, creds_host = netloc.rsplit("@", 1)
            if not user:
                user, _, password = old_creds.partition(":")
                from urllib.parse import unquote

                user, password = unquote(user), unquote(password)
        scheme, rest = parts.scheme, (parts.path, parts.query, parts.fragment)
    else:
        try:
            port = int(port)
        except (TypeError, ValueError):
            port = RTSP_PORT
        creds_host = f"[{host}]:{port}" if ":" in host else f"{host}:{port}"
        scheme, rest = "rtsp", ("/" + path, "", "")

    def build(secret: str) -> str:
        creds = ""
        if user:
            creds = quote(user, safe="") + (":" + secret if password else "") + "@"
        return urlunsplit((scheme, creds + creds_host, *rest))

    return build(quote(password, safe="")), build("***")


class StreamReader(threading.Thread):
    """Legge lo stream in un thread e tiene solo l'ultimo fotogramma: se l'analisi e' piu' lenta
    della telecamera non si accumula ritardo."""

    def __init__(self, url: str) -> None:
        super().__init__(daemon=True)
        self.url = url
        self.cap = None
        self.frame = None
        self.seq = 0
        self.lock = threading.Lock()
        self.closed = threading.Event()
        self.failed = threading.Event()

    def open(self) -> bool:
        import os

        # TCP: niente fotogrammi rovinati dai pacchetti persi
        os.environ.setdefault("OPENCV_FFMPEG_CAPTURE_OPTIONS", "rtsp_transport;tcp")
        wait_ms = int(STREAM_TIMEOUT * 1000)      # senza, OpenCV aspetta 30 secondi prima di arrendersi
        self.cap = cv2.VideoCapture(self.url, cv2.CAP_FFMPEG, [cv2.CAP_PROP_OPEN_TIMEOUT_MSEC, wait_ms,
                                                              cv2.CAP_PROP_READ_TIMEOUT_MSEC, wait_ms])
        return self.cap.isOpened()

    def run(self) -> None:
        while not self.closed.is_set():
            ok, frame = self.cap.read()
            if not ok:
                self.failed.set()
                break
            with self.lock:
                self.frame, self.seq = frame, self.seq + 1
        self.cap.release()

    def latest(self, seen: int, timeout: float, stop: threading.Event):
        """Aspetta un fotogramma piu' nuovo di `seen`: (numero, fotogramma) oppure None."""
        deadline = time.time() + timeout
        while time.time() < deadline and not stop.is_set() and not self.failed.is_set():
            with self.lock:
                if self.seq != seen:
                    return self.seq, self.frame
            time.sleep(0.002)
        return None

    def close(self) -> None:
        self.closed.set()


def list_monitors() -> list[str]:
    try:
        import mss

        with mss.mss() as sct:
            mons = sct.monitors
            out = [f"0: {tr('tutti')} ({mons[0]['width']}x{mons[0]['height']})"]
            for i, m in enumerate(mons[1:], start=1):
                out.append(f"{i}: {m['width']}x{m['height']}")
            return out
    except Exception:  # noqa: BLE001
        return ["0: (mss?)"]


def beep() -> None:
    try:
        if sys.platform.startswith("win"):
            import winsound

            winsound.Beep(1000, 150)
        else:
            sys.stdout.write("\a")
            sys.stdout.flush()
    except Exception:  # noqa: BLE001
        pass


def available_models() -> list[str]:
    out = [label for label, fname in MODELS.items() if (MODELS_DIR / fname).exists()]
    return out or list(MODELS.keys())


def available_devices() -> list[str]:
    """Voci di Esecuzione: Auto e CPU sempre; GPU se c'e' DirectML (qualsiasi scheda DX12) o CUDA."""
    from .detector import available_providers

    avail = available_providers()
    out = ["Auto", "CPU"]
    if "DmlExecutionProvider" in avail:
        out.append("GPU (DirectML)")
    if "CUDAExecutionProvider" in avail:
        out.append("GPU CUDA")
    return out


COLOR_VOTES = 12    # misure del colore per oggetto; dopo, solo una ogni tanto
STABLE_FRAMES = 3   # fotogrammi con l'oggetto intero prima di confrontarlo con i filtri


def core(frame, x1, y1, x2, y2):
    """Parte centrale del riquadro (senza i margini, dove c'e' lo sfondo)."""
    w, h = x2 - x1, y2 - y1
    a, b = x1 + int(w * 0.15), x2 - int(w * 0.15)
    c, d = y1 + int(h * 0.15), y2 - int(h * 0.25)
    if b - a < 4 or d - c < 4:
        a, b, c, d = x1, x2, y1, y2
    return frame[max(0, c):d, max(0, a):b]


def on_edge(x1, y1, x2, y2, fw, fh, margin: int = 4) -> bool:
    """Riquadro tagliato dal bordo dell'inquadratura (oggetto che entra o esce)."""
    return x1 <= margin or y1 <= margin or x2 >= fw - margin or y2 >= fh - margin


def majority_color(votes: Counter) -> str:
    known = [(n, c) for n, c in votes.most_common() if n and n != "sconosciuto"]
    if known:
        return known[0][0]
    return next(iter(votes), "") if votes else ""


# ----------------------------------------------------------------- disegno

# Colore del mirino (in BGR): rosso vivo, perche' deve saltare all'occhio su qualsiasi video.
RETICLE = (30, 20, 255)
RETICLE_SHADOW = (12, 9, 7)      # fondo  #07090c


def draw_reticle(img, x1, y1, x2, y2, scale: float) -> None:
    """Mirino a linee sottili nello stile del tema: staffe smussate staccate dall'oggetto, contorno
    a filo con tacche graduate, anello e croce aperta al centro. Ogni linea ha sotto un
    alone scuro sfumato, cosi' resta leggibile sul chiaro e sullo scuro senza ingrossarla."""
    fh, fw = img.shape[:2]
    w, h = x2 - x1, y2 - y1
    if w < 6 or h < 6:
        return
    t = max(1, int(round(scale)))            # spessore di tutte le linee
    side = min(w, h)
    big = side > 46                          # sugli oggetti piccoli restano solo le staffe
    off = int(round(3 * scale))              # le staffe stanno appena fuori dall'oggetto
    bx1, by1, bx2, by2 = x1 - off, y1 - off, x2 + off, y2 + off
    mx, my = (x1 + x2) // 2, (y1 + y2) // 2
    lines: list[tuple[list, tuple]] = []     # (punti della spezzata, colore)

    # staffe agli angoli, con lo spigolo smussato
    arm = int(min(max(side * 0.18, 7), 60 * scale))
    cut = min(int(round(4 * scale)), arm // 2)
    for cx, cy, dx, dy in ((bx1, by1, 1, 1), (bx2, by1, -1, 1), (bx1, by2, 1, -1), (bx2, by2, -1, -1)):
        lines.append(([(cx + dx * arm, cy), (cx + dx * cut, cy), (cx, cy + dy * cut), (cx, cy + dy * arm)],
                      RETICLE))

    if big:
        # tacche graduate: lunga a meta' lato, corte ai quarti
        long_t, short_t = int(min(max(side * 0.07, 5), 16 * scale)), int(min(max(side * 0.03, 3), 7 * scale))
        for frac, n in ((0.5, long_t), (0.25, short_t), (0.75, short_t)):
            px, py = int(x1 + w * frac), int(y1 + h * frac)
            lines += [([(px, y1), (px, y1 + n)], RETICLE), ([(px, y2), (px, y2 - n)], RETICLE),
                      ([(x1, py), (x1 + n, py)], RETICLE), ([(x2, py), (x2 - n, py)], RETICLE)]
        # croce aperta al centro
        r = int(min(max(side * 0.045, 4), 11 * scale))
        ext = int(r * 1.3)
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            lines.append(([(mx + dx * (r + 2 * t), my + dy * (r + 2 * t)),
                           (mx + dx * (r + 2 * t + ext), my + dy * (r + 2 * t + ext))], RETICLE))

    # alone scuro sfumato, solo nella zona del mirino
    pad = off + 3 * t + 2
    rx1, ry1, rx2, ry2 = max(0, bx1 - pad), max(0, by1 - pad), min(fw, bx2 + pad), min(fh, by2 + pad)
    if rx2 <= rx1 or ry2 <= ry1:
        return
    roi = img[ry1:ry2, rx1:rx2]
    under = roi.copy()
    origin = np.array((rx1, ry1), np.int32)
    shapes = [(np.array(pts, np.int32) - origin, color) for pts, color in lines]
    for pts, _color in shapes:
        cv2.polylines(under, [pts], False, RETICLE_SHADOW, t + 2, cv2.LINE_AA)
    if big:
        cv2.circle(under, (mx - rx1, my - ry1), r, RETICLE_SHADOW, t + 2, cv2.LINE_AA)
    cv2.addWeighted(under, 0.38, roi, 0.62, 0, dst=roi)
    # contorno dell'oggetto: un filo rosso
    edge = roi.copy()
    cv2.rectangle(edge, (x1 - rx1, y1 - ry1), (x2 - rx1, y2 - ry1), RETICLE, t, cv2.LINE_AA)
    cv2.addWeighted(edge, 0.75, roi, 0.25, 0, dst=roi)

    # linee nitide sopra
    for pts, color in shapes:
        cv2.polylines(roi, [pts], False, color, t + 1 if len(pts) == 4 else t, cv2.LINE_AA)   # staffe piu' marcate
    if big:
        cv2.circle(roi, (mx - rx1, my - ry1), r, RETICLE, t, cv2.LINE_AA)
        cv2.circle(roi, (mx - rx1, my - ry1), t, RETICLE, -1, cv2.LINE_AA)


def draw_matched(frame, elapsed_sec, matched_ids, boxes_now):
    """Copia del fotogramma con il mirino sugli oggetti trovati e l'orario in alto a sinistra."""
    img = frame.copy()
    w = img.shape[1]
    scale = max(1.0, w / 900)
    for tid in matched_ids:
        box = boxes_now.get(tid)
        if box is not None:
            draw_reticle(img, box[0], box[1], box[2], box[3], scale)
    # orario: targhetta scura con la barretta d'accento, come i titoli dei riquadri
    fsc = 0.55 * scale
    txt = hms(elapsed_sec)
    (tw, th), bl = cv2.getTextSize(txt, cv2.FONT_HERSHEY_DUPLEX, fsc, 1)
    m, pad = int(10 * scale), int(7 * scale)
    cv2.rectangle(img, (m, m), (m + tw + pad * 3, m + th + pad * 2), RETICLE_SHADOW, -1)
    cv2.rectangle(img, (m, m), (m + max(2, int(2 * scale)), m + th + pad * 2), RETICLE, -1)
    cv2.putText(img, txt, (m + pad * 2, m + pad + th), cv2.FONT_HERSHEY_DUPLEX, fsc, (230, 221, 213), 1,
                cv2.LINE_AA)
    return img


# ------------------------------------------------------------------ worker

class AnalysisWorker(threading.Thread):
    def __init__(self, params: dict, msg_queue) -> None:
        super().__init__(daemon=True)
        self.p = params
        self.q = msg_queue
        self.stop_flag = threading.Event()

    def log(self, text: str, tag: str = "INFO", status: bool = False) -> None:
        """Riga del registro, con l'etichetta tradotta; errori e avvisi vanno anche nella riga di stato."""
        self.q.put(("log", f"[{tr(tag)}] {text}"))
        if status or tag in ("ERRORE", "ATTENZIONE"):
            self.q.put(("status", text))

    @staticmethod
    def _match_text(e: dict) -> str:
        """Un match in una riga, nella lingua dell'interfaccia (registro e rapporto)."""
        speed = tr(e["speed"]) if e["speed"] != "-" else "-"
        return (f"{tr(e['label'])} ID{e['id']}  " + tr("colore={c} velocità={s} zona={z}", c=tr(e["color"]),
                                                       s=speed, z=tr(e["zone"])))

    def run(self) -> None:
        try:
            self._run()
        except Exception as e:  # noqa: BLE001
            import traceback

            self.log(str(e), "ERRORE")
            self.q.put(("log", traceback.format_exc()))
            self.q.put(("done", None))

    def _open_video(self):
        cap = cv2.VideoCapture(self.p["source"])
        if not cap.isOpened():
            return None
        fps = cap.get(cv2.CAP_PROP_FPS) or 25.0
        fw = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        fh = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        return {"cap": cap, "fps": fps, "fw": fw, "fh": fh, "total": total, "kind": "video"}

    def _open_desktop(self):
        import mss

        sct = mss.mss()
        mons = sct.monitors
        idx = self.p["monitor_idx"]
        if idx < 0 or idx >= len(mons):
            idx = 0
        mon = mons[idx]
        bbox = {"left": mon["left"], "top": mon["top"], "width": mon["width"], "height": mon["height"]}
        if self.p["mode"] == MODE_AREA:
            # il rettangolo tracciato dall'utente, tenuto dentro il desktop
            every = mons[0]
            left, top, width, height = (int(v) for v in self.p["area"])
            left = min(max(left, every["left"]), every["left"] + every["width"] - 16)
            top = min(max(top, every["top"]), every["top"] + every["height"] - 16)
            width = max(16, min(width, every["left"] + every["width"] - left))
            height = max(16, min(height, every["top"] + every["height"] - top))
            bbox = {"left": left, "top": top, "width": width - width % 2, "height": height - height % 2}
        fps = float(self.p.get("desktop_fps", 15))
        return {"sct": sct, "bbox": bbox, "fps": fps, "fw": bbox["width"], "fh": bbox["height"],
                "total": 0, "kind": "desktop"}

    def _open_stream(self):
        """Collega lo stream e aspetta il primo fotogramma, da cui si prende la misura."""
        reader = StreamReader(self.p["source"])
        if not reader.open():
            return None
        fps = reader.cap.get(cv2.CAP_PROP_FPS) or 0
        if not 1 <= fps <= 120:       # molte telecamere dichiarano valori senza senso
            fps = 25.0
        reader.start()
        first = reader.latest(0, STREAM_TIMEOUT, self.stop_flag)
        if first is None:
            reader.close()
            return None
        fh, fw = first[1].shape[:2]
        return {"reader": reader, "seq": 0, "fps": fps, "fw": fw, "fh": fh, "total": 0, "kind": "stream"}

    def _grab_stream(self, src):
        """Prossimo fotogramma dello stream; se cade prova a ricollegarsi. None quando si rinuncia."""
        for attempt in range(STREAM_RETRIES + 1):
            got = src["reader"].latest(src["seq"], STREAM_TIMEOUT, self.stop_flag)
            if got is not None:
                src["seq"], frame = got
                if frame.shape[:2] == (src["fh"], src["fw"]):
                    return frame
                return cv2.resize(frame, (src["fw"], src["fh"]))    # la telecamera ha cambiato risoluzione
            if self.stop_flag.is_set():
                return None
            src["reader"].close()
            if attempt == STREAM_RETRIES:
                break
            self.log(tr("Stream interrotto: riprovo a collegarmi ({n}/{tot})", n=attempt + 1, tot=STREAM_RETRIES),
                     "ATTENZIONE")
            if self.stop_flag.wait(2.0):
                return None
            reader = StreamReader(self.p["source"])
            if reader.open():
                reader.start()
            else:
                reader.failed.set()
            src["reader"], src["seq"] = reader, 0
        self.log(tr("Stream perso: chiudo l'analisi e scrivo il rapporto."), "ERRORE")
        return None

    @staticmethod
    def _grab_desktop(src):
        shot = src["sct"].grab(src["bbox"])
        frame = np.array(shot)
        if frame.shape[-1] == 4:
            frame = frame[..., :3]
        return np.ascontiguousarray(frame)

    def _preview(self, img) -> None:
        """Manda all'interfaccia il fotogramma gia' ridotto alla misura dell'anteprima."""
        pw, ph = self.p.get("preview_size") or (0, 0)
        h, w = img.shape[:2]
        if pw > 0 and ph > 0:
            scale = min(pw / w, ph / h)
            if scale < 1:
                img = cv2.resize(img, (max(1, int(w * scale)), max(1, int(h * scale))),
                                 interpolation=cv2.INTER_AREA)
        self.q.put(("frame", img))

    def _stats(self, **values) -> None:
        self.q.put(("stats", values))

    def _run(self) -> None:
        from .detector import Detector, Tracker
        from .tracking import Narrator, TrackedObject, center, dominant_color, speed_label, zone_label

        p = self.p
        model_path = Path(p["model_path"])
        if not model_path.exists():
            self.log(tr("Modello non trovato: {path}", path=model_path), "ERRORE")
            self.q.put(("done", None))
            return

        self.log(tr("Carico il modello {name}", name=model_path.name))
        detector = Detector(str(model_path), p["device_key"])
        for err in detector.errors:
            self.log(tr("provider non usato: {err}", err=err[:200]), "ATTENZIONE")
        self.log(tr("Esecuzione: {provider}  (ingresso {size}px)",
                    provider=detector.provider.replace("ExecutionProvider", ""), size=detector.size), status=True)

        if p["mode"] == MODE_FILE:
            src = self._open_video()
            if src is None:
                self.log(tr("Impossibile aprire {path}", path=p["source"]), "ERRORE")
                self.q.put(("done", None))
                return
            self.log(tr("Video {w}x{h} @ {fps} fps, {n} fotogrammi", w=src["fw"], h=src["fh"],
                        fps=f"{src['fps']:.1f}", n=src["total"]))
        elif p["mode"] == MODE_RTSP:
            self.log(tr("Mi collego a {url}", url=p["source_label"]))
            src = self._open_stream()
            if src is None:
                if not self.stop_flag.is_set():
                    self.log(tr("Impossibile aprire lo stream {url}: controlla indirizzo, porta, flusso e "
                                "credenziali.", url=p["source_label"]), "ERRORE")
                self.q.put(("done", None))
                return
            self.log(f"Stream {src['fw']}x{src['fh']} @ {src['fps']:.0f} fps")
        else:
            try:
                src = self._open_desktop()
            except Exception as e:  # noqa: BLE001
                self.log(f"desktop: {e}", "ERRORE")
                self.q.put(("done", None))
                return
            where = f"  ({src['bbox']['left']}, {src['bbox']['top']})" if p["mode"] == MODE_AREA else ""
            self.log(f"Desktop {src['fw']}x{src['fh']}{where} @ {src['fps']:.0f} fps")

        fps, fw, fh, total = src["fps"], src["fw"], src["fh"], src["total"]
        out_dir = Path(p["out_dir"])
        out_dir.mkdir(parents=True, exist_ok=True)
        stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        base_name = {MODE_FILE: Path(p["source"]).stem, MODE_DESKTOP: f"desktop_{stamp}",
                     MODE_AREA: f"area_{stamp}"}.get(p["mode"], f"rtsp_{stamp}")

        frame_step = max(1, int(p["frame_step"]))
        filters = tr("oggetto={o} colore={c} direzione={d} velocità={s} zona={z}", o=tr(p["obj_it"]),
                     c=tr(p["color"]), d=tr(p["direction_label"]), s=tr(p["speed"]), z=tr(p["zone"]))
        self.log(f"Preset: {tr(p['preset'])}  conf={p['conf']:.2f}  step={frame_step}")
        self.log(tr("Filtri: {filters}", filters=filters))

        tracked = {}
        color_votes = defaultdict(Counter)
        class_votes = defaultdict(Counter)
        seen_whole = defaultdict(int)
        narrator = Narrator(fps, fw, fh, min_frames=max(4, int(fps * 0.3)))
        move_ivl = max(10, int(fps * 0.5))
        last_move = defaultdict(lambda: -999)

        pre_n = int(fps * float(p["pre_sec"]))
        post_n = int(fps * float(p["post_sec"]))
        buffer_frames = deque(maxlen=pre_n + 1)   # fotogrammi prima del match, per l'inizio dello spezzone

        clip_writer = None
        clip_remaining = 0
        clip_idx = 0
        fourcc = cv2.VideoWriter_fourcc(*"mp4v")

        target_aliases = p["obj_aliases"]
        want_color = None if p["color"] == ANY else p["color"]
        want_dir = DIRECTIONS[p["direction_label"]]
        want_speed = None if p["speed"] == ANY else p["speed"]
        want_zone = None if p["zone"] == ANY else p["zone"]
        min_conf = float(p["conf"])

        allowed_aliases = {a.lower() for aliases in OBJECTS_IT_TO_EN.values() for a in aliases}
        allowed_classes = {i for i, n in enumerate(detector.names) if n.lower() in allowed_aliases}
        # come ByteTrack: si rilevano anche i riquadri deboli, che tengono in vita i tracciati
        det_conf = max(0.05, min(0.1, min_conf))
        tracker = Tracker(high=min_conf, low=det_conf, new_track=min_conf, max_lost=max(10, int(fps)))

        frame_idx = 0
        match_events = []
        t_log = time.time()
        t_preview = 0.0
        preview_period = 1.0 / 25.0
        frame_period = 1.0 / max(fps, 1)
        alert_cooldown = 1.5
        last_alert = 0.0
        t_start = time.time()
        last_boxes_now = {}
        last_matched_now = set()

        while not self.stop_flag.is_set():
            t_frame = time.time()

            if src["kind"] == "video":
                ret, frame = src["cap"].read()
                if not ret:
                    break
                elapsed_sec = frame_idx / max(fps, 1)
            elif src["kind"] == "stream":
                frame = self._grab_stream(src)
                if frame is None:
                    break
                elapsed_sec = time.time() - t_start
            else:
                frame = self._grab_desktop(src)
                elapsed_sec = time.time() - t_start

            frame_idx += 1
            buffer_frames.append(frame)     # nessuna copia: sul fotogramma originale non si disegna mai

            triggered_now = False

            if frame_idx % frame_step != 0:
                # il fotogramma annotato si disegna solo se serve: per lo spezzone aperto o per l'anteprima
                now = time.time()
                show = now - t_preview > preview_period
                if clip_writer is not None or show:
                    annotated = draw_matched(frame, elapsed_sec, last_matched_now, last_boxes_now)
                    if clip_writer is not None:
                        clip_writer.write(annotated)
                        clip_remaining -= 1
                        if clip_remaining <= 0:
                            clip_writer.release()
                            clip_writer = None
                    if show:
                        self._preview(annotated)
                        t_preview = now
                continue

            dets = detector.detect(frame, conf=det_conf, iou=0.45, classes=allowed_classes)
            track_out = tracker.update(dets)

            active_ids = set()
            boxes_now = {}
            matched_now = set()

            for tid, det in track_out:
                cls = int(det[5])
                lbl_en = detector.names[cls]
                conf = float(det[4])
                x1, y1, x2, y2 = map(int, det[:4])
                cx, cy = center((x1, y1, x2, y2))
                active_ids.add(tid)
                boxes_now[tid] = (x1, y1, x2, y2, lbl_en, conf)

                if tid not in tracked:
                    tracked[tid] = TrackedObject(track_id=tid, label=lbl_en, color="",
                                                 first_seen=frame_idx, last_seen=frame_idx, active=True)
                    tracked[tid].positions.append((cx, cy, frame_idx))
                else:
                    obj = tracked[tid]
                    obj.last_seen = frame_idx
                    obj.active = True
                    obj.positions.append((cx, cy, frame_idx))
                    if len(obj.positions) > 200:
                        obj.positions = obj.positions[-200:]

                obj = tracked[tid]
                if conf < min_conf:          # riquadro debole: serve solo a non perdere il tracciato
                    continue
                # Colore a maggioranza sui fotogrammi, misurato al centro del riquadro: un oggetto che
                # entra dal bordo o la strada attorno non decidono piu' il colore una volta per tutte.
                edge = on_edge(x1, y1, x2, y2, fw, fh)
                votes = sum(color_votes[tid].values())
                if (not edge and (votes < COLOR_VOTES or frame_idx % 10 == 0)) or not votes:
                    color_votes[tid][dominant_color(core(frame, x1, y1, x2, y2))] += 1
                obj.color = majority_color(color_votes[tid])
                # Anche il tipo si decide a maggioranza (pesata sulla confidenza): mentre entra dal
                # bordo un furgone viene spesso visto come "car", poi come "truck".
                if not edge or not class_votes[tid]:
                    class_votes[tid][lbl_en] += conf
                obj.label = class_votes[tid].most_common(1)[0][0]
                if not edge:
                    seen_whole[tid] += 1
                if seen_whole[tid] < STABLE_FRAMES and frame_idx - obj.first_seen < fps * 3:
                    continue    # tipo e colore non ancora affidabili: si aspetta qualche fotogramma
                if not label_matches(obj.label, target_aliases):
                    continue
                if want_color is not None and obj.color != want_color:
                    continue

                sp_lbl = ""
                zn_lbl = zone_label(cx, fw)
                motion_filter = want_dir is not None or want_speed is not None or want_zone is not None
                if len(obj.positions) >= narrator.min_frames:
                    # la velocita' si misura sempre, cosi' compare nell'elenco anche senza filtri sul movimento
                    recent = obj.positions[-narrator.min_frames:]
                    dx = recent[-1][0] - recent[0][0]
                    dy = recent[-1][1] - recent[0][1]
                    dist = (dx ** 2 + dy ** 2) ** 0.5
                    spf = dist / len(recent)
                    sp_lbl = speed_label(spf)
                    if motion_filter:
                        if not match_direction(dx, dy, fw, fh, want_dir):
                            continue
                        if want_speed is not None and sp_lbl != want_speed:
                            continue
                        if want_zone is not None and zn_lbl != want_zone:
                            continue
                elif motion_filter:
                    continue

                matched_now.add(tid)
                triggered_now = True

                if frame_idx - last_move[tid] >= move_ivl:
                    last_move[tid] = frame_idx
                    obj_it = next((k for k, al in OBJECTS_IT_TO_EN.items() if label_matches(obj.label, al)),
                                  obj.label)
                    ts_now = hms(elapsed_sec)
                    event = {"frame": frame_idx, "ts": ts_now, "id": tid, "label": obj_it,
                             "color": obj.color, "speed": sp_lbl or "-", "zone": zn_lbl}
                    match_events.append(event)
                    self.q.put(("match", event))
                    self.q.put(("log", f"[{ts_now}] " + self._match_text(event)))
                    if time.time() - last_alert > alert_cooldown:
                        last_alert = time.time()
                        self.q.put(("alert", f"{tr(obj_it)}  ·  {ts_now}"))
                        beep()

            for tid, obj in tracked.items():
                if obj.active and tid not in active_ids:
                    obj.active = False

            last_boxes_now = boxes_now
            last_matched_now = matched_now

            now = time.time()
            show = now - t_preview > preview_period
            annotated = None
            if triggered_now or clip_writer is not None or show:
                annotated = draw_matched(frame, elapsed_sec, matched_now, boxes_now)

            if triggered_now:
                if clip_writer is None:
                    clip_idx += 1
                    clip_path = out_dir / f"{base_name}_match_{clip_idx:03d}.mp4"
                    clip_writer = cv2.VideoWriter(str(clip_path), fourcc, fps, (fw, fh))
                    for bf in list(buffer_frames)[:-1]:
                        clip_writer.write(bf)
                    self.log(clip_path.name, "CLIP")
                clip_remaining = post_n

            if clip_writer is not None:
                clip_writer.write(annotated)
                clip_remaining -= 1
                if clip_remaining <= 0 and not triggered_now:
                    clip_writer.release()
                    clip_writer = None

            if show:
                self._preview(annotated)
                t_preview = now

            if now - t_log > 0.5:
                self._stats(
                    live=src["kind"] != "video",
                    pct=(frame_idx / total) if src["kind"] == "video" and total > 0 else 0.0,
                    elapsed=hms(elapsed_sec),
                    frame=frame_idx, total=total,
                    fps=frame_idx / max(now - t_start, 0.001),
                    clips=clip_idx, matches=len(match_events),
                    wall=hms(now - t_start),
                )
                t_log = now

            if src["kind"] == "desktop":
                elapsed = time.time() - t_frame
                if elapsed < frame_period:
                    time.sleep(frame_period - elapsed)

        if src["kind"] == "video":
            src["cap"].release()
        elif src["kind"] == "stream":
            src["reader"].close()
        else:
            try:
                src["sct"].close()
            except Exception:  # noqa: BLE001
                pass
        if clip_writer is not None:
            clip_writer.release()

        rep_path = out_dir / f"{base_name}_match_report.txt"
        with rep_path.open("w", encoding="utf-8") as f:
            f.write(f"=== {tr('ANALISI')}: {base_name} ===\n")
            f.write(f"{tr('Sorgente')}: {tr(p['mode'])}  ({p.get('source_label') or p['source']})\n")
            f.write(f"{tr('Modello')}: {model_path.name}\n")
            f.write(f"{tr('Esecuzione')}: {p['device_label']}\n")
            f.write(f"Preset: {tr(p['preset'])}  step={frame_step}  conf={min_conf:.2f}\n")
            f.write(tr("Filtri: {filters}", filters=filters) + "\n\n")
            f.write(f"{tr('Match')}: {len(match_events)}  {tr('Spezzoni')}: {clip_idx}\n\n")
            for e in match_events:
                f.write(f"[{e['ts']}] {self._match_text(e)}\n")

        self.log(tr("{n} spezzoni e rapporto in {path}", n=clip_idx, path=out_dir), "OK")
        self._stats(live=False, pct=1.0, clips=clip_idx, matches=len(match_events), final=True,
                    report=str(rep_path))
        self.q.put(("done", str(out_dir)))
