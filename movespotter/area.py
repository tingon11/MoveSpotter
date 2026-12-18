# MoveSpotter — ricerca di oggetti in movimento nei video.  Copyright (C) 2026 Andrea Cumini <andrea@osintinfo.net>
"""Scelta dell'area del desktop da catturare: un velo su tutti i monitor su cui si trascina il rettangolo."""

from __future__ import annotations

import tkinter as tk

from . import theme
from .engine import virtual_screen
from .i18n import tr

MIN_SIDE = 32          # un'area piu' piccola di cosi' e' quasi sempre un clic sbagliato


class AreaSelector(tk.Toplevel):
    """Finestra a tutto desktop, semitrasparente. Si trascina per tracciare il rettangolo;
    al rilascio chiama on_done((sinistra, alto, larghezza, altezza)) in pixel dello schermo,
    oppure on_done(None) se si annulla con Esc o con il tasto destro."""

    def __init__(self, master, on_done, current=None) -> None:
        super().__init__(master)
        self.on_done = on_done
        self.left, self.top, width, height = virtual_screen()
        if width <= 0 or height <= 0:
            self.left, self.top, width, height = 0, 0, self.winfo_screenwidth(), self.winfo_screenheight()
        self.overrideredirect(True)
        self.geometry(f"{width}x{height}{self.left:+d}{self.top:+d}")
        self.attributes("-topmost", True)
        self.attributes("-alpha", 0.45)
        self.configure(background=theme.BG)

        self.canvas = tk.Canvas(self, highlightthickness=0, borderwidth=0, background=theme.BG, cursor="crosshair")
        self.canvas.pack(fill="both", expand=True)
        self.start: tuple[int, int] | None = None
        self.rect = None
        self.guides = [self.canvas.create_line(0, 0, 0, 0, fill=theme.ACCENT_DIM, dash=(2, 4)) for _ in range(2)]
        self.hint = self.canvas.create_text(
            width // 2, 60, fill=theme.TEXT, font=(theme.ui_font(), 15, "bold"), justify="center",
            text=tr("Trascina per tracciare l'area da catturare") + "\n" + tr("Esc o tasto destro per annullare"))
        self.readout = self.canvas.create_text(0, 0, fill=theme.BTN_TEXT, font=(theme.mono_font(), 12, "bold"),
                                               anchor="sw", text="")
        if current:      # l'area di prima resta disegnata come riferimento
            x, y, w, h = current
            self.canvas.create_rectangle(x - self.left, y - self.top, x - self.left + w, y - self.top + h,
                                         outline=theme.TEXT_DIM, dash=(4, 4))

        self.canvas.bind("<ButtonPress-1>", self._press)
        self.canvas.bind("<B1-Motion>", self._drag)
        self.canvas.bind("<ButtonRelease-1>", self._release)
        self.canvas.bind("<Motion>", self._move)
        self.canvas.bind("<Button-3>", lambda _e: self._finish(None))
        self.bind("<Escape>", lambda _e: self._finish(None))
        self.after(50, self._take_focus)

    def _take_focus(self) -> None:
        try:
            self.lift()
            self.focus_force()
            self.grab_set()
        except tk.TclError:
            pass

    def _move(self, event) -> None:
        w, h = self.canvas.winfo_width(), self.canvas.winfo_height()
        self.canvas.coords(self.guides[0], event.x, 0, event.x, h)
        self.canvas.coords(self.guides[1], 0, event.y, w, event.y)

    def _press(self, event) -> None:
        self.start = (event.x, event.y)
        self.canvas.itemconfigure(self.hint, state="hidden")
        if self.rect is None:
            self.rect = self.canvas.create_rectangle(event.x, event.y, event.x, event.y, outline=theme.ACCENT,
                                                     width=2, fill=theme.SELECT_BG)
            self.canvas.tag_raise(self.readout)

    def _box(self, event) -> tuple[int, int, int, int]:
        x0, y0 = self.start
        x1 = min(max(event.x, 0), self.canvas.winfo_width())
        y1 = min(max(event.y, 0), self.canvas.winfo_height())
        return min(x0, x1), min(y0, y1), abs(x1 - x0), abs(y1 - y0)

    def _drag(self, event) -> None:
        if self.start is None:
            return
        self._move(event)
        x, y, w, h = self._box(event)
        self.canvas.coords(self.rect, x, y, x + w, y + h)
        self.canvas.coords(self.readout, x + 4, max(18, y - 4))
        self.canvas.itemconfigure(self.readout, text=f"{w} × {h}")

    def _release(self, event) -> None:
        if self.start is None:
            return
        x, y, w, h = self._box(event)
        self.start = None
        if w < MIN_SIDE or h < MIN_SIDE:      # troppo piccola: si resta in attesa di un altro trascinamento
            self.canvas.coords(self.rect, 0, 0, 0, 0)
            self.canvas.itemconfigure(self.readout, text="")
            self.canvas.itemconfigure(self.hint, state="normal")
            return
        self._finish((x + self.left, y + self.top, w, h))

    def _finish(self, area) -> None:
        try:
            self.grab_release()
        except tk.TclError:
            pass
        self.destroy()
        self.on_done(area)
