# MoveSpotter — ricerca di oggetti in movimento nei video.  Copyright (C) 2026 Andrea Cumini <andrea@osintinfo.net>
"""Componenti riusati dall'interfaccia: riquadri, pulsanti, scelte, note e dialoghi
(stesso aspetto di PCSnex / MotionCut)."""

from __future__ import annotations

import tkinter as tk
from typing import Callable

import customtkinter as ctk

from . import frameless, theme
from .i18n import tr


class Card(ctk.CTkFrame):
    """Riquadro bordato con titolo in maiuscolo e barretta d'accento; il contenuto va in `body`."""

    def __init__(self, parent, title: str, fonts: theme.Fonts) -> None:
        super().__init__(parent, fg_color=theme.PANEL, border_width=1,
                         border_color=theme.BORDER, corner_radius=4)
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        head = ctk.CTkFrame(self, fg_color="transparent", corner_radius=0)
        head.grid(row=0, column=0, sticky="ew", padx=theme.PAD, pady=(theme.PAD - 2, 0))
        ctk.CTkFrame(head, fg_color=theme.ACCENT, width=2, height=11, corner_radius=0).pack(
            side="left", padx=(0, 7))
        self.title_label = ctk.CTkLabel(head, text=title.upper(), font=fonts.title,
                                        text_color=theme.TEXT_DIM, anchor="w", height=14)
        self.title_label.pack(side="left", fill="x")
        # spazio a destra del titolo per contatori o comandi (1x1: un frame vuoto chiederebbe 200x200)
        self.head_right = ctk.CTkFrame(head, fg_color="transparent", corner_radius=0, width=1, height=1)
        self.head_right.pack(side="right")

        self.body = ctk.CTkFrame(self, fg_color="transparent", corner_radius=0)
        self.body.grid(row=1, column=0, sticky="nsew", padx=theme.PAD, pady=(theme.GAP, theme.PAD))


def button(parent, text: str, command, primary: bool = False, width: int = 0, danger: bool = False,
           **kwargs) -> ctk.CTkButton:
    """Pulsante principale (accento), secondario (neutro) o distruttivo (bordo rosso)."""
    if danger:
        kwargs.setdefault("fg_color", "transparent")
        kwargs.setdefault("hover_color", theme.HOVER)
        kwargs.setdefault("border_width", 1)
        kwargs.setdefault("border_color", theme.ERR)
        kwargs.setdefault("text_color", theme.ERR)
    elif not primary:
        kwargs.setdefault("fg_color", theme.NEUTRAL)
        kwargs.setdefault("hover_color", theme.NEUTRAL_HOVER)
        kwargs.setdefault("text_color", theme.TEXT)
    kwargs.setdefault("font", (theme.ui_font(), 12, "bold"))
    kwargs.setdefault("height", 30)
    if width:
        kwargs["width"] = width
    return ctk.CTkButton(parent, text=text, command=command, **kwargs)


def icon_button(parent, glyph: str, fallback: str, command, fonts: theme.Fonts,
                width: int = 34) -> ctk.CTkButton:
    """Pulsante quadrato con un glifo di Segoe Fluent Icons (o un carattere di riserva)."""
    has_icons = bool(theme.icon_font())
    return ctk.CTkButton(
        parent, text=glyph if has_icons else fallback, command=command, width=width, height=30,
        corner_radius=4, fg_color=theme.NEUTRAL, hover_color=theme.NEUTRAL_HOVER,
        text_color=theme.TEXT, font=fonts.icon(13) if has_icons else fonts.bold,
    )


def caption(parent, text: str, fonts: theme.Fonts, **kwargs) -> ctk.CTkLabel:
    """Etichetta di campo in maiuscolo, piccola e attenuata."""
    kwargs.setdefault("text_color", theme.TEXT_FAINT)
    return ctk.CTkLabel(parent, text=text.upper(), font=fonts.caption, anchor="w", **kwargs)


def note(parent, text: str, fonts: theme.Fonts, wraplength: int = 0) -> ctk.CTkLabel:
    """Testo esplicativo attenuato."""
    return ctk.CTkLabel(parent, text=text, font=fonts.small, text_color=theme.TEXT_DIM,
                        anchor="w", justify="left", wraplength=wraplength)


def rule(parent, horizontal: bool) -> ctk.CTkFrame:
    """Filetto di separazione da un pixel."""
    size = {"height": 1} if horizontal else {"width": 1}
    return ctk.CTkFrame(parent, fg_color=theme.BORDER, corner_radius=0, **size)


class Choice(ctk.CTkOptionMenu):
    """Menu a tendina con l'aspetto del tema. `values` sono le voci in italiano, che restano le
    chiavi usate dal programma e da config.json: a schermo compaiono tradotte (translate=False
    per le voci che non sono testo, come i monitor)."""

    def __init__(self, master, values: list[str], value: str, fonts: theme.Fonts,
                 command: Callable[[str], None] | None = None, translate: bool = True, **kwargs) -> None:
        kwargs.setdefault("height", 30)
        kwargs.setdefault("width", 60)
        self._translate = translate
        self._keys: list[str] = []
        self._labels: list[str] = []
        self._user_command = command
        super().__init__(master, values=[], command=self._picked, dynamic_resizing=False,
                         font=fonts.body, dropdown_font=fonts.body, **kwargs)
        self.set_values(values, value)

    def set_values(self, values: list[str], value: str | None = None) -> None:
        self._keys = list(values)
        self._labels = [tr(v) for v in values] if self._translate else list(values)
        super().configure(values=self._labels)
        self.set(value if value in self._keys else self._keys[0])

    def _picked(self, label: str) -> None:
        if self._user_command is not None:
            self._user_command(self.get())

    def get(self) -> str:
        label = super().get()
        return self._keys[self._labels.index(label)] if label in self._labels else label

    def set(self, value: str) -> None:
        super().set(self._labels[self._keys.index(value)] if value in self._keys else value)


class Segmented(ctk.CTkFrame):
    """Scelta tra poche voci affiancate: la voce attiva su fondo d'accento."""

    def __init__(self, master, fonts: theme.Fonts, options: list[str], value: str,
                 command: Callable[[str], None] | None = None, width: int = 0) -> None:
        super().__init__(master, fg_color=theme.PANEL, corner_radius=4, border_width=1, border_color=theme.BORDER)
        self._command = command
        self._buttons: dict[str, ctk.CTkButton] = {}
        self.key = value if value in options else options[0]
        for column, key in enumerate(options):
            item = ctk.CTkButton(self, text=key, height=26, corner_radius=3, font=fonts.small,
                                 width=width or 0, command=lambda k=key: self._chosen(k))
            item.grid(row=0, column=column, padx=(3 if column == 0 else 0, 3), pady=3, sticky="ew")
            self.grid_columnconfigure(column, weight=1)
            self._buttons[key] = item
        self.select(self.key)

    def get(self) -> str:
        return self.key

    def _chosen(self, key: str) -> None:
        if str(self._buttons[key].cget("state")) == "disabled":
            return
        self.select(key)
        if self._command is not None:
            self._command(key)

    def select(self, key: str) -> None:
        self.key = key
        for name, item in self._buttons.items():
            if name == key:
                item.configure(fg_color=theme.ACCENT_BG, hover_color=theme.ACCENT_BG, text_color=theme.ACCENT)
            else:
                item.configure(fg_color="transparent", hover_color=theme.HOVER, text_color=theme.TEXT_DIM)

    def set_enabled(self, enabled: bool) -> None:
        for item in self._buttons.values():
            item.configure(state="normal" if enabled else "disabled")


GLYPH_MINIMIZE = "\ue921"
GLYPH_MAXIMIZE = "\ue922"
GLYPH_RESTORE = "\ue923"
GLYPH_CLOSE = "\ue8bb"


def window_buttons(root, master, on_close: Callable[[], None]) -> ctk.CTkFrame:
    """Riduci / massimizza / chiudi, disegnati nell'intestazione (finestra senza barra)."""
    family = theme.icon_font()
    glyphs = (GLYPH_MINIMIZE, GLYPH_MAXIMIZE, GLYPH_CLOSE) if family else ("—", "□", "✕")
    restore = GLYPH_RESTORE if family else "❐"
    font = ctk.CTkFont(family=family or theme.ui_font(), size=10 if family else 13)
    box = ctk.CTkFrame(master, fg_color="transparent", corner_radius=0)
    buttons = []
    for glyph, command, hover in (
        (glyphs[0], root.iconify, theme.HOVER),
        (glyphs[1], lambda: frameless.toggle_maximize(root), theme.HOVER),
        (glyphs[2], on_close, theme.CLOSE_HOVER),
    ):
        item = ctk.CTkButton(box, text=glyph, command=command, width=46, height=34, corner_radius=0,
                             fg_color="transparent", hover_color=hover, text_color=theme.TEXT_DIM, font=font)
        item.pack(side="left")
        buttons.append(item)

    def sync(event=None) -> None:
        if event is not None and event.widget is not root:
            return
        try:
            glyph = restore if root.state() == "zoomed" else glyphs[1]
            if buttons[1].winfo_exists() and buttons[1].cget("text") != glyph:
                buttons[1].configure(text=glyph)
        except tk.TclError:
            pass

    root.bind("<Configure>", sync, add="+")
    sync()
    return box


class MicroTabs(ctk.CTkFrame):
    """Striscia di linguette piccole: la linguetta attiva ha il testo e il filo sotto in accento."""

    def __init__(self, master, fonts: theme.Fonts, options: list[str], value: str,
                 command: Callable[[str], None] | None = None) -> None:
        super().__init__(master, fg_color="transparent", corner_radius=0)
        self._command = command
        self._enabled = True
        self._tabs: dict[str, tuple[ctk.CTkButton, ctk.CTkFrame]] = {}
        self.key = value if value in options else options[0]
        for column, key in enumerate(options):
            cell = ctk.CTkFrame(self, fg_color="transparent", corner_radius=0, width=1, height=1)
            cell.grid(row=0, column=column, padx=(0, 2))
            item = ctk.CTkButton(cell, text=tr(key).upper(), height=22, width=10, corner_radius=0, border_spacing=0,
                                 font=(theme.mono_font(), 10, "bold"), fg_color="transparent",
                                 text_color_disabled=theme.TEXT_FAINT, command=lambda k=key: self._chosen(k))
            item.pack(padx=10)
            line = ctk.CTkFrame(cell, height=2, width=1, corner_radius=0, fg_color="transparent")
            line.pack(fill="x")
            self._tabs[key] = (item, line)
        self.select(self.key)

    def get(self) -> str:
        return self.key

    def _chosen(self, key: str) -> None:
        if not self._enabled:
            return
        self.select(key)
        if self._command is not None:
            self._command(key)

    def select(self, key: str) -> None:
        self.key = key
        for name, (item, line) in self._tabs.items():
            active = name == key
            item.configure(text_color=theme.ACCENT if active else theme.TEXT_DIM,
                           hover_color=theme.PANEL if active else theme.HOVER)
            line.configure(fg_color=theme.ACCENT if active else "transparent")

    def set_enabled(self, enabled: bool) -> None:
        """Durante l'analisi le altre linguette si spengono; quella attiva resta leggibile."""
        self._enabled = enabled
        for name, (item, _line) in self._tabs.items():
            item.configure(state="normal" if enabled or name == self.key else "disabled")


# ----------------------------------------------------------------- dialoghi

_ACCENT = {"info": theme.ACCENT, "warning": theme.WARN, "error": theme.ERR}
_LABEL = {"info": "INFO", "warning": "ATTENZIONE", "error": "ERRORE"}     # tradotte quando si mostrano


def message(root, kind: str, title: str, text: str, fonts: theme.Fonts) -> None:
    """Finestra di messaggio modale nel tema del programma (al posto di tkinter.messagebox)."""
    win = ctk.CTkToplevel(root)
    win.title(title)
    win.resizable(False, False)
    win.transient(root)
    box = ctk.CTkFrame(win, fg_color=theme.PANEL, border_width=1, border_color=theme.BORDER, corner_radius=4)
    box.pack(fill="both", expand=True, padx=10, pady=10)
    head = ctk.CTkFrame(box, fg_color="transparent")
    head.pack(fill="x", padx=18, pady=(16, 6))
    ctk.CTkFrame(head, fg_color=_ACCENT.get(kind, theme.ACCENT), width=2, height=11, corner_radius=0).pack(
        side="left", padx=(0, 7))
    ctk.CTkLabel(head, text=f"{tr(_LABEL.get(kind, 'INFO'))}  ·  {title.upper()}", font=fonts.title,
                 text_color=_ACCENT.get(kind, theme.TEXT_DIM), anchor="w").pack(side="left")
    ctk.CTkLabel(box, text=text, font=fonts.body, text_color=theme.TEXT, justify="left", anchor="w",
                 wraplength=420).pack(fill="x", padx=18, pady=(0, 16))
    row = ctk.CTkFrame(box, fg_color="transparent")
    row.pack(fill="x", padx=18, pady=(0, 16))

    def close() -> None:
        try:
            win.grab_release()
        except tk.TclError:
            pass
        win.destroy()

    button(row, "OK", close, primary=True, width=90).pack(side="right")
    win.protocol("WM_DELETE_WINDOW", close)
    win.bind("<Escape>", lambda _e: close())
    win.bind("<Return>", lambda _e: close())
    win.update_idletasks()
    w, h = win.winfo_reqwidth(), win.winfo_reqheight()
    x = root.winfo_rootx() + (root.winfo_width() - w) // 2
    y = root.winfo_rooty() + (root.winfo_height() - h) // 3
    win.geometry(f"+{max(x, 0)}+{max(y, 0)}")
    frameless.style_titlebar(win, theme.BG, theme.TEXT_SOFT, theme.BORDER)
    win.after(50, lambda: (win.lift(), win.focus_force(), win.grab_set()) if win.winfo_exists() else None)
