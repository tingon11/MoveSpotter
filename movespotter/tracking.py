# MoveSpotter — ricerca di oggetti in movimento nei video.  Copyright (C) 2026 Andrea Cumini <andrea@osintinfo.net>
"""Strumenti del tracciamento (dal vecchio analyze_video.py): colori dei riquadri, colore
dominante, oggetti tracciati, zona e velocita', narratore degli eventi."""

import cv2
import numpy as np
from collections import defaultdict
from dataclasses import dataclass, field
from typing import Optional

# ──────────────────────────────────────────────────────────────────────────────
# PALETTE COLORI PER BOUNDING BOX (BGR)
# ──────────────────────────────────────────────────────────────────────────────
BOX_COLORS = [
    (0,255,0),(0,0,255),(255,0,0),(0,255,255),
    (255,0,255),(0,165,255),(128,0,128),(255,128,0),
    (0,128,255),(128,255,0),(255,0,128),(0,255,128),
]

def box_color(track_id: int) -> tuple:
    return BOX_COLORS[int(track_id) % len(BOX_COLORS)]

# ──────────────────────────────────────────────────────────────────────────────
# RILEVAMENTO COLORE DOMINANTE OGGETTO
# ──────────────────────────────────────────────────────────────────────────────
COLOR_NAMES = {
    "bianco": ([0,0,180],   [180,60,255]),
    "nero":   ([0,0,0],     [180,255,50]),
    "rosso":  ([0,100,100], [10,255,255]),
    "blu":    ([100,50,50], [130,255,255]),
    "verde":  ([40,50,50],  [80,255,255]),
    "giallo": ([20,100,100],[35,255,255]),
    "arancio":([10,100,100],[20,255,255]),
    "grigio": ([0,0,60],    [180,50,180]),
    "argento":([0,0,180],   [180,30,255]),
}

def dominant_color(bgr_roi: np.ndarray) -> str:
    if bgr_roi is None or bgr_roi.size == 0:
        return ""
    hsv = cv2.cvtColor(bgr_roi, cv2.COLOR_BGR2HSV)
    best, best_score = "sconosciuto", 0
    for name, (lo, hi) in COLOR_NAMES.items():
        mask = cv2.inRange(hsv, np.array(lo), np.array(hi))
        score = mask.sum() / 255
        if score > best_score:
            best_score = score
            best = name
    return best if best_score > 50 else "sconosciuto"

# ──────────────────────────────────────────────────────────────────────────────
# STRUTTURE DATI PER TRACKING
# ──────────────────────────────────────────────────────────────────────────────
@dataclass
class TrackedObject:
    track_id:   int
    label:      str
    color:      str         = ""
    positions:  list        = field(default_factory=list)  # [(cx, cy, frame_idx)]
    first_seen: int         = 0
    last_seen:  int         = 0
    active:     bool        = True
    described:  bool        = False   # narrazione "apparsa" emessa

def center(xyxy):
    x1, y1, x2, y2 = xyxy
    return int((x1+x2)/2), int((y1+y2)/2)

def direction_label(dx: float, dy: float, fw: int, fh: int) -> str:
    """Traduce delta-pixel in label direzionale."""
    parts = []
    thr_h = fw * 0.03
    thr_v = fh * 0.03
    if   dx >  thr_h: parts.append("destra→sinistra" if False else "sinistra")
    elif dx < -thr_h: parts.append("destra")
    if   dy >  thr_v: parts.append("basso")
    elif dy < -thr_v: parts.append("alto")

    if not parts:
        return "fermo"
    # dx>0 → si muove verso destra, dx<0 verso sinistra
    # (sistema coord OpenCV: x cresce a destra)
    horiz = ""
    if   dx >  thr_h: horiz = "da sinistra verso destra"
    elif dx < -thr_h: horiz = "da destra verso sinistra"
    vert = ""
    if   dy >  thr_v: vert = "verso il basso"
    elif dy < -thr_v: vert = "verso l'alto"

    if horiz and vert:
        return f"{horiz} e {vert}"
    return horiz or vert

def zone_label(cx: int, fw: int) -> str:
    third = fw // 3
    if cx < third:        return "sinistra"
    elif cx < 2 * third:  return "centro"
    else:                 return "destra"

def speed_label(pixels_per_frame: float) -> str:
    if pixels_per_frame < 2:   return "lentamente"
    elif pixels_per_frame < 8: return "a velocità moderata"
    else:                      return "velocemente"

# ──────────────────────────────────────────────────────────────────────────────
# NARRAZIONE EVENTI
# ──────────────────────────────────────────────────────────────────────────────
class Narrator:
    def __init__(self, fps: float, fw: int, fh: int, min_frames: int = 8):
        self.fps        = fps
        self.fw         = fw
        self.fh         = fh
        self.min_frames = min_frames      # ignora oggetti visti < N frame
        self.events: list[dict] = []      # {frame, ts, text}

    def ts(self, frame_idx: int) -> str:
        secs = frame_idx / max(self.fps, 1)
        m, s = divmod(int(secs), 60)
        return f"{m:02d}:{s:02d}"

    def emit(self, frame_idx: int, text: str):
        self.events.append({
            "frame": frame_idx,
            "ts":    self.ts(frame_idx),
            "text":  text,
        })

    def on_appear(self, obj: TrackedObject, frame_idx: int):
        color_str = f"{obj.color} " if obj.color not in ("sconosciuto","") else ""
        cx = obj.positions[-1][0] if obj.positions else self.fw//2
        zone = zone_label(cx, self.fw)
        self.emit(frame_idx,
            f"[{self.ts(frame_idx)}] Appare un/una {color_str}{obj.label} "
            f"nella zona {zone}."
        )

    def on_disappear(self, obj: TrackedObject, frame_idx: int):
        if len(obj.positions) < self.min_frames:
            return
        dur = (obj.last_seen - obj.first_seen) / max(self.fps, 1)
        color_str = f"{obj.color} " if obj.color not in ("sconosciuto","") else ""
        self.emit(frame_idx,
            f"[{self.ts(frame_idx)}] {obj.label.capitalize()} {color_str}"
            f"(ID {obj.track_id}) scompare dopo {dur:.1f}s."
        )

    def on_movement(self, obj: TrackedObject, frame_idx: int):
        if len(obj.positions) < self.min_frames:
            return
        # Calcola vettore movimento su ultimi N campioni
        recent = obj.positions[-self.min_frames:]
        dx = recent[-1][0] - recent[0][0]
        dy = recent[-1][1] - recent[0][1]
        dist = (dx**2 + dy**2)**0.5
        spf  = dist / len(recent)           # pixel per frame
        if spf < 1.5:                        # troppo fermo
            return
        direction = direction_label(dx, dy, self.fw, self.fh)
        speed     = speed_label(spf)
        color_str = f"{obj.color} " if obj.color not in ("sconosciuto","") else ""
        cx = recent[-1][0]
        zone = zone_label(cx, self.fw)
        self.emit(frame_idx,
            f"[{self.ts(frame_idx)}] {obj.label.capitalize()} {color_str}"
            f"(ID {obj.track_id}) si sposta {direction} "
            f"{speed}, ora in zona {zone}."
        )

# ──────────────────────────────────────────────────────────────────────────────
# DISEGNO FRAME ANNOTATO
# ──────────────────────────────────────────────────────────────────────────────
