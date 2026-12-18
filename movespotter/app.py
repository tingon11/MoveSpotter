# MoveSpotter — ricerca di oggetti in movimento nei video.  Copyright (C) 2026 Andrea Cumini <andrea@osintinfo.net>
"""Finestra principale di MoveSpotter (stesso aspetto di PCSnex / MotionCut).

Finestra senza barra del titolo, tutta dedicata al video: intestazione con logo e
stato, in alto le linguette delle quattro sorgenti con sotto i parametri comuni, il video che occupa il resto, una riga di
stato con avanzamento e contatori, e il piede. Match e registro stanno in un
pannello che si apre a richiesta. Le impostazioni si salvano in config.json.
"""

from __future__ import annotations

import json
import os
import queue
import sys
import tkinter as tk
from pathlib import Path
from tkinter import filedialog

import cv2
import customtkinter as ctk
from PIL import Image, ImageTk

from . import APP_NAME, CREDITS, __version__, engine, frameless, secret, terms, theme, welcome
from .area import AreaSelector
from .i18n import LANGUAGES, language, set_language, system_language, tr
from .engine import (ANY, COLORS, DIRECTIONS, MODE_AREA, MODE_DESKTOP, MODE_FILE, MODE_RTSP, MODEL_DEFAULT, MODELS,
                     MODELS_DIR, OBJECTS_IT_LIST, OBJECTS_IT_TO_EN, PRESET_LIST, PRESETS, RTSP_PORT, SOURCE_MODES,
                     SPEEDS, ZONES)
from .widgets import Choice, MicroTabs, button, caption, icon_button, message, rule, window_buttons

DEFAULT_SIZE = "1360x880"
MIN_SIZE = (1180, 640)
LOG_MAX = 800
MATCH_MAX = 500
FIELD_H = 28              # altezza dei campi della barra dei parametri
# MOVESPOTTER_CONFIG: un altro file di impostazioni, per le prove (quello vero non viene toccato)
CONFIG_FILE = Path(os.environ.get("MOVESPOTTER_CONFIG") or engine.app_dir() / "config.json")

GLYPH_FOLDER = "\ued25"
GLYPH_FILE = "\ue8e5"
GLYPH_REFRESH = "\ue72c"
GLYPH_CLEAR = "\ue894"
GLYPH_HELP = "\ue897"

STATE_COLORS = {"idle": theme.TEXT_FAINT, "running": theme.ACCENT, "live": theme.OK, "waiting": theme.WARN,
                "done": theme.OK, "stopped": theme.WARN, "failed": theme.ERR}

DEFAULTS = {
    "language": "",               # vuoto al primo avvio: si usa la lingua di Windows
    "geometry": DEFAULT_SIZE,
    "mode": MODE_FILE,
    "video": "",
    "out_dir": str(engine.app_dir() / "matches"),
    "desktop_fps": 15,
    "area": None,                 # [sinistra, alto, larghezza, altezza] in pixel dello schermo
    "rtsp_user": "",
    "rtsp_pass": "",              # cifrata con la protezione dati di Windows (vedi secret.py)
    "rtsp_host": "",
    "rtsp_port": RTSP_PORT,
    "rtsp_path": "",
    "pre_sec": 2.0,
    "post_sec": 3.0,
    "model": MODEL_DEFAULT,
    "device": "Auto",
    "preset": "Bilanciato",
    "step": 1,
    "conf": 0.30,
    "object": ANY,
    "color": ANY,
    "direction": ANY,
    "speed": ANY,
    "zone": ANY,
    "details": False,
    "terms_accepted": "",         # versione dei termini accettata (terms.TERMS_VERSION) e quando
    "terms_accepted_at": "",
}


class Config:
    """Impostazioni in config.json; un file rovinato vale come assente."""

    def __init__(self) -> None:
        self._data = dict(DEFAULTS)
        try:
            loaded = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
            if isinstance(loaded, dict):
                self._data.update({k: v for k, v in loaded.items() if k in DEFAULTS})
        except (OSError, ValueError):
            pass

    def get(self, key: str):
        return self._data.get(key, DEFAULTS.get(key))

    def set(self, key: str, value) -> None:
        self._data[key] = value

    def save(self) -> None:
        try:
            CONFIG_FILE.write_text(json.dumps(self._data, indent=2, ensure_ascii=False), encoding="utf-8")
        except OSError:
            pass


class LiveView(tk.Canvas):
    """Fotogramma adattato alla tela (con bande ai lati) e un testo quando non c'e' nulla da mostrare."""

    def __init__(self, master, placeholder: str = "") -> None:
        super().__init__(master, highlightthickness=0, borderwidth=0, background=theme.INPUT)
        self.placeholder = placeholder
        self.frame = None
        self._photo = None
        self.size = [1, 1]      # misura della tela, letta dal motore per ridurre i fotogrammi
        self.bind("<Configure>", self._resized, add="+")

    def _resized(self, event) -> None:
        self.size[0], self.size[1] = max(1, event.width), max(1, event.height)
        self.redraw()

    def show(self, frame_bgr) -> None:
        self.frame = frame_bgr
        self.redraw()

    def clear(self) -> None:
        self.frame = None
        self.redraw()

    def redraw(self) -> None:
        self.delete("all")
        cw, ch = self.size
        if self.frame is None:
            if self.placeholder:
                self.create_text(cw // 2, ch // 2, text=self.placeholder, fill=theme.TEXT_DIM,
                                 font=(theme.ui_font(), 11), width=max(200, cw - 80), justify="center")
            return
        img = self.frame
        h, w = img.shape[:2]
        scale = min(cw / w, ch / h)
        nw, nh = max(1, int(w * scale)), max(1, int(h * scale))
        if abs(nw - w) > 2 or abs(nh - h) > 2:   # il motore manda gia' la misura giusta: di solito non serve
            img = cv2.resize(img, (nw, nh), interpolation=cv2.INTER_AREA if scale < 1 else cv2.INTER_LINEAR)
        self._photo = ImageTk.PhotoImage(Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB)))
        self.create_image(cw // 2, ch // 2, image=self._photo, anchor="center")


class _FirstRun:
    """Quello che la finestra iniziale (welcome.py) scrive: lingua scelta e termini accettati."""

    def __init__(self, language_code: str) -> None:
        self.language = language_code
        self.terms_accepted = ""
        self.terms_accepted_at = ""


class App(ctk.CTk):
    """Finestra unica: intestazione, parametri, video, riga di stato e piede."""

    def __init__(self, source: str | None = None) -> None:
        self.config_store = Config()
        saved_language = str(self.config_store.get("language") or "")
        set_language(saved_language if saved_language in LANGUAGES else system_language())
        theme.apply()
        super().__init__()

        self.title(APP_NAME)
        self.minsize(*MIN_SIZE)
        try:
            self.geometry(str(self.config_store.get("geometry")) or DEFAULT_SIZE)
        except tk.TclError:
            self.geometry(DEFAULT_SIZE)
        theme.set_icon(self)
        # senza barra del titolo di sistema: l'intestazione fa da barra
        self.frameless = frameless.make_frameless(self, border_color=theme.BORDER)

        # prima apertura (o termini nuovi): scelta della lingua, poi termini d'uso nella lingua scelta;
        # il programma parte solo dopo "Accetto", con "Rifiuto" si chiude
        first_time = not self.config_store.get("terms_accepted")       # mai accettati: e' la prima apertura
        need_language = first_time or saved_language not in LANGUAGES
        if need_language or self.config_store.get("terms_accepted") != terms.TERMS_VERSION:
            self._first_run = _FirstRun(saved_language if not need_language else "")
            self.withdraw()
            welcome.run(self, self._first_run, need_language,
                        on_accept=lambda: self._after_welcome(source), on_reject=self.destroy)
            return
        self._init_rest(source)

    def _after_welcome(self, source: str | None) -> None:
        """Termini accettati: salva lingua e accettazione, mostra la finestra principale e completa l'avvio."""
        first = self._first_run
        set_language(first.language)
        self.config_store.set("language", first.language)
        self.config_store.set("terms_accepted", first.terms_accepted)
        self.config_store.set("terms_accepted_at", first.terms_accepted_at)
        self.config_store.save()
        self.deiconify()
        self._init_rest(source)

    def _init_rest(self, source: str | None) -> None:
        self.fonts = theme.Fonts()
        self.worker: engine.AnalysisWorker | None = None
        self.msg_queue: queue.Queue = queue.Queue()
        self.last_out_dir: str | None = None
        self.last_report: str | None = None
        self._alert_job: str | None = None
        self._close_when_done = False
        self._match_count = 0
        self._details_shown = False

        self.manual_win = None
        if source:
            self.config_store.set("video", source)
            self.config_store.set("mode", MODE_FILE)
        self._build_all()
        self.bind("<F1>", lambda _e: self._open_manual())
        self.bind("<F5>", lambda _e: self.start())
        self.bind("<Escape>", lambda _e: self.stop())
        self.bind("<F6>", lambda _e: self._toggle_details())
        self.protocol("WM_DELETE_WINDOW", self._on_close)
        self.after(50, self._poll_queue)

    # ------------------------------------------------------------ costruzione

    def _build_all(self) -> None:
        """Costruisce l'interfaccia nella lingua corrente, dai valori salvati in config_store."""
        self._details_shown = False
        self._build()
        self._mode_chosen(self.mode_switch.get())
        self._preset_chosen(self.preset_choice.get())
        self._paint_engine()
        self._refresh_source()
        self._paint_state(tr("In attesa"), "idle")
        self.status(tr("Pronto."))
        if self.config_store.get("details"):
            self._toggle_details()

    def _language_chosen(self, name: str) -> None:
        """Cambia lingua e ricostruisce la finestra; le impostazioni scelte restano."""
        code = next((c for c, n in LANGUAGES.items() if n == name), "it")
        if code == language():
            return
        if self.worker is not None and self.worker.is_alive():
            self.language_choice.set(LANGUAGES[language()])      # non durante un'analisi
            return
        self._save_settings()
        set_language(code)
        self.config_store.set("language", code)
        self.config_store.save()
        self._clear_alert_now()
        manual_open = self.manual_win is not None and bool(self.manual_win.winfo_exists())
        for child in self.winfo_children():
            child.destroy()
        self.manual_win = None
        self._build_all()
        if manual_open:
            self._open_manual()            # il manuale aperto si riapre nella nuova lingua, scritte comprese

    def _clear_alert_now(self) -> None:
        if self._alert_job is not None:
            self.after_cancel(self._alert_job)
            self._alert_job = None

    def _open_manual(self) -> None:
        """Il manuale docs/manual/<lingua>/MANUAL.md in una finestra del programma (inglese se la lingua manca)."""
        from . import manual

        path = manual.manual_path(language())
        if not path:
            message(self, "error", tr("Manuale"),
                    tr("Manuale non trovato: {path}", path=manual.MANUAL_DIR / language() / "MANUAL.md"), self.fonts)
            return
        try:
            manual.open_manual(self, str(path))
        except Exception as exc:  # noqa: BLE001
            message(self, "error", tr("Manuale"), str(exc), self.fonts)

    def _build(self) -> None:
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(4, weight=1)          # il video prende tutto lo spazio che resta

        self._build_header()                          # riga 0
        rule(self, horizontal=True).grid(row=1, column=0, sticky="ew")
        self._build_params()                          # riga 2
        rule(self, horizontal=True).grid(row=3, column=0, sticky="ew")
        self._build_video()                           # riga 4
        self._build_details()                         # riga 5 (nascosta finche' non la si apre)
        rule(self, horizontal=True).grid(row=6, column=0, sticky="ew")
        self._build_status()                          # riga 7
        rule(self, horizontal=True).grid(row=8, column=0, sticky="ew")
        self._build_footer()                          # riga 9

    def _build_header(self) -> None:
        """Intestazione: logo, sorgente, stato. Fa anche da barra del titolo."""
        header = ctk.CTkFrame(self, fg_color=theme.BG, corner_radius=0, height=44)
        header.grid(row=0, column=0, sticky="ew")
        header.grid_propagate(False)
        header.grid_columnconfigure(2, weight=1)
        header.grid_rowconfigure(0, weight=1)

        brand = ctk.CTkFrame(header, fg_color="transparent")
        brand.grid(row=0, column=0, sticky="w", padx=(18, 0))
        logo = theme.logo(17)
        if logo is not None:
            name = ctk.CTkLabel(brand, text="", image=logo)
        else:
            name = ctk.CTkLabel(brand, text=APP_NAME.upper(), font=(theme.mono_font(), 15, "bold"))
        name.pack(side="left")
        version = ctk.CTkLabel(brand, text=f"   v{__version__}", font=(theme.mono_font(), 10),
                               text_color=theme.TEXT_DIM)
        version.pack(side="left", pady=(3, 0))
        subtitle = ctk.CTkLabel(brand, text="  ·  moving object finder", font=(theme.mono_font(), 10),
                                text_color=theme.TEXT_FAINT)
        subtitle.pack(side="left", pady=(3, 0))

        chip = ctk.CTkFrame(header, fg_color=theme.PANEL, corner_radius=4, border_width=1,
                            border_color=theme.BORDER, height=30)
        chip.grid(row=0, column=1, sticky="w", padx=(20, 0))
        tag = ctk.CTkLabel(chip, text=tr("Sorgente").upper(), font=self.fonts.caption, text_color=theme.TEXT_FAINT)
        tag.pack(side="left", padx=(10, 6), pady=2)
        self.source_chip = ctk.CTkLabel(chip, text=tr("nessuna"), font=self.fonts.bold, text_color=theme.TEXT_DIM,
                                        anchor="w", width=190)
        self.source_chip.pack(side="left", padx=(0, 10), pady=2)

        spacer = ctk.CTkFrame(header, fg_color="transparent", height=1)
        spacer.grid(row=0, column=2, sticky="ew")

        right = ctk.CTkFrame(header, fg_color="transparent")
        right.grid(row=0, column=3, sticky="e", padx=(0, 12))
        self.state_dot = ctk.CTkLabel(right, text="●", font=(theme.mono_font(), 12), text_color=theme.TEXT_FAINT)
        self.state_dot.pack(side="left", padx=(0, 6))
        self.state_label = ctk.CTkLabel(right, text=tr("Pronto"), font=self.fonts.bold, text_color=theme.TEXT_SOFT)
        self.state_label.pack(side="left", padx=(0, 16))
        self.manual_button = button(right, tr("Manuale"), self._open_manual, height=26, width=84)
        self.manual_button.pack(side="left", padx=(0, 6))
        self.language_choice = Choice(right, list(LANGUAGES.values()), LANGUAGES[language()], self.fonts,
                                      command=self._language_chosen, translate=False, height=26, width=112)
        self.language_choice.pack(side="left")

        if self.frameless:
            window_buttons(self, header, self._on_close).grid(row=0, column=4, sticky="ne", padx=(4, 0))
            for widget in (header, brand, name, version, subtitle, spacer, right, tag, chip,
                           self.source_chip, self.state_dot, self.state_label):
                frameless.enable_drag(self, widget)

    # ------------------------------------------------------- barra dei parametri

    def _field(self, row, column: int, title: str, weight: int = 0, last: bool = False) -> ctk.CTkFrame:
        """Casella di un parametro: etichetta sopra, il campo va messo dentro il frame restituito."""
        box = ctk.CTkFrame(row, fg_color="transparent", corner_radius=0)
        box.grid(row=0, column=column, sticky="ew", padx=(0, 0 if last else 10))
        row.grid_columnconfigure(column, weight=weight)
        box.grid_columnconfigure(0, weight=1)
        label = caption(box, tr(title) if title else "", self.fonts, height=12)
        label.grid(row=0, column=0, columnspan=4, sticky="w")
        box.caption = label
        return box

    def _choice(self, row, column: int, title: str, values: list[str], key: str, width: int,
                weight: int = 0, command=None) -> Choice:
        box = self._field(row, column, title, weight)
        choice = Choice(box, values, str(self.config_store.get(key)), self.fonts, command=command,
                        height=FIELD_H, width=width)
        choice.grid(row=1, column=0, sticky="ew", pady=(2, 0))
        return choice

    def _entry(self, box, variable, width: int = 0, column: int = 0, mono: bool = False) -> ctk.CTkEntry:
        entry = ctk.CTkEntry(box, textvariable=variable, height=FIELD_H,
                             font=self.fonts.mono if mono else self.fonts.body, **({"width": width} if width else {}))
        entry.grid(row=1, column=column, sticky="ew" if not width else "w", pady=(2, 0))
        return entry

    def _build_params(self) -> None:
        """In alto le linguette delle sorgenti, ognuna con le sue impostazioni; sotto i parametri
        comuni a tutte: uscita, motore e precisione su una riga, filtri e comandi sull'altra."""
        c, f = self.config_store, self.fonts
        bar = ctk.CTkFrame(self, fg_color=theme.PANEL, corner_radius=0)
        bar.grid(row=2, column=0, sticky="ew")
        bar.grid_columnconfigure(0, weight=1)

        # ---- linguette delle sorgenti
        strip = ctk.CTkFrame(bar, fg_color=theme.BG, corner_radius=0)
        strip.grid(row=0, column=0, sticky="ew")
        self.mode_switch = MicroTabs(strip, f, SOURCE_MODES, str(c.get("mode")), command=self._mode_chosen)
        self.mode_switch.pack(side="left", padx=(14, 0), pady=(3, 0))
        rule(bar, horizontal=True).grid(row=1, column=0, sticky="ew")

        self.dfps_var = ctk.StringVar(value=f"{float(c.get('desktop_fps')):g}")
        self.source_rows: dict[str, ctk.CTkFrame] = {}

        def page(mode: str) -> ctk.CTkFrame:
            row = ctk.CTkFrame(bar, fg_color="transparent", corner_radius=0)
            row.grid(row=2, column=0, sticky="ew", padx=14, pady=(7, 7))
            self.source_rows[mode] = row
            return row

        def fps_field(row, column: int) -> None:
            box = self._field(row, column, "Fotogrammi al secondo", last=True)
            self._entry(box, self.dfps_var, width=62, mono=True)

        # file video
        row = page(MODE_FILE)
        box = self._field(row, 0, "File video", weight=1, last=True)
        self.video_var = ctk.StringVar(value=str(c.get("video")))
        entry = self._entry(box, self.video_var)
        entry.configure(placeholder_text=tr("Scegli il video…"))
        self._small_icon(box, GLYPH_FILE, "…", self._pick_video).grid(row=1, column=1, padx=(4, 0), pady=(2, 0))
        self.video_var.trace_add("write", lambda *_a: self._refresh_source())

        # desktop dal vivo: un monitor intero
        row = page(MODE_DESKTOP)
        box = self._field(row, 0, "Monitor", weight=1)
        monitors = engine.list_monitors()
        self.monitor_choice = Choice(box, monitors, monitors[0], f, height=FIELD_H, translate=False,
                                     command=lambda _v: self._refresh_source())
        self.monitor_choice.grid(row=1, column=0, sticky="ew", pady=(2, 0))
        self._small_icon(box, GLYPH_REFRESH, "↻", self._refresh_monitors).grid(row=1, column=1, padx=(4, 0),
                                                                               pady=(2, 0))
        fps_field(row, 1)

        # desktop, solo un'area tracciata dall'utente
        row = page(MODE_AREA)
        box = self._field(row, 0, "Area da catturare", weight=1)
        self.area: list[int] | None = self._valid_area(c.get("area"))
        self.area_label = ctk.CTkLabel(box, text="", font=f.mono, anchor="w", height=FIELD_H, corner_radius=4,
                                       fg_color=theme.INPUT, text_color=theme.TEXT_SOFT)
        self.area_label.grid(row=1, column=0, sticky="ew", pady=(2, 0))
        button(box, tr("Configura"), self._configure_area, width=92, height=FIELD_H).grid(row=1, column=1, padx=(4, 0),
                                                                                    pady=(2, 0))
        fps_field(row, 1)

        # stream RTSP
        row = page(MODE_RTSP)
        self.rtsp_vars = {
            "user": ctk.StringVar(value=str(c.get("rtsp_user"))),
            "pass": ctk.StringVar(value=secret.reveal(c.get("rtsp_pass"))),
            "host": ctk.StringVar(value=str(c.get("rtsp_host"))),
            "port": ctk.StringVar(value=str(c.get("rtsp_port") or RTSP_PORT)),
            "path": ctk.StringVar(value=str(c.get("rtsp_path"))),
        }
        box = self._field(row, 0, "Login", weight=2)
        self._entry(box, self.rtsp_vars["user"])
        box = self._field(row, 1, "Password", weight=2)
        self._entry(box, self.rtsp_vars["pass"]).configure(show="•")
        box = self._field(row, 2, "Host", weight=4)
        self._entry(box, self.rtsp_vars["host"]).configure(placeholder_text="192.168.1.10")
        box = self._field(row, 3, "Porta")
        self._entry(box, self.rtsp_vars["port"], width=66, mono=True)
        box = self._field(row, 4, "Flusso", weight=4, last=True)
        self._entry(box, self.rtsp_vars["path"]).configure(placeholder_text="Streaming/Channels/101")
        for variable in self.rtsp_vars.values():
            variable.trace_add("write", lambda *_a: self._refresh_source())

        rule(bar, horizontal=True).grid(row=3, column=0, sticky="ew")

        # ---- parametri comuni, riga 1: uscita, spezzoni, motore, precisione
        row = ctk.CTkFrame(bar, fg_color="transparent", corner_radius=0)
        row.grid(row=4, column=0, sticky="ew", padx=14, pady=(7, 0))

        box = self._field(row, 0, "Cartella di uscita", weight=1)
        self.out_var = ctk.StringVar(value=str(c.get("out_dir")))
        self._entry(box, self.out_var)
        self._small_icon(box, GLYPH_FOLDER, "…", self._pick_outdir).grid(row=1, column=1, padx=(4, 0), pady=(2, 0))

        box = self._field(row, 1, "Sec. prima")
        self.pre_var = ctk.StringVar(value=f"{float(c.get('pre_sec')):g}")
        self._entry(box, self.pre_var, width=62, mono=True)
        box = self._field(row, 2, "Sec. dopo")
        self.post_var = ctk.StringVar(value=f"{float(c.get('post_sec')):g}")
        self._entry(box, self.post_var, width=62, mono=True)

        self.model_choice = self._choice(row, 3, "Modello", list(MODELS.keys()), "model", 150,
                                         command=lambda _v: self._paint_engine())
        box = self._field(row, 4, "Esecuzione")
        self.device_choice = Choice(box, engine.available_devices(), str(c.get("device")), f, height=FIELD_H,
                                    width=136, command=lambda _v: self._paint_engine())
        self.device_choice.grid(row=1, column=0, sticky="ew", pady=(2, 0))

        self.preset_choice = self._choice(row, 5, "Preset", PRESET_LIST, "preset", 124, command=self._preset_chosen)

        box = self._field(row, 6, "Fotogrammi analizzati")
        self.step_var = ctk.IntVar(value=int(c.get("step")))
        self.step_slider = ctk.CTkSlider(box, from_=1, to=5, number_of_steps=4, variable=self.step_var, width=90,
                                         height=16, command=lambda _v: self._paint_sliders())
        self.step_slider.grid(row=1, column=0, sticky="ew", pady=(8, 6))
        self.step_value = ctk.CTkLabel(box, text="", font=f.mono, text_color=theme.TEXT_SOFT, width=40, anchor="e")
        self.step_value.grid(row=1, column=1, padx=(4, 0))

        box = self._field(row, 7, "Confidenza minima", last=True)
        self.conf_var = ctk.DoubleVar(value=float(c.get("conf")))
        self.conf_slider = ctk.CTkSlider(box, from_=0.1, to=0.9, number_of_steps=80, variable=self.conf_var,
                                         width=90, height=16, command=lambda _v: self._paint_sliders())
        self.conf_slider.grid(row=1, column=0, sticky="ew", pady=(8, 6))
        self.conf_value = ctk.CTkLabel(box, text="", font=f.mono, text_color=theme.TEXT_SOFT, width=36, anchor="e")
        self.conf_value.grid(row=1, column=1, padx=(4, 0))

        # ---- parametri comuni, riga 2: filtri e comandi
        row = ctk.CTkFrame(bar, fg_color="transparent", corner_radius=0)
        row.grid(row=5, column=0, sticky="ew", padx=14, pady=(6, 9))

        self.obj_choice = self._choice(row, 0, "Oggetto", OBJECTS_IT_LIST, "object", 110, weight=1)
        self.color_choice = self._choice(row, 1, "Colore", COLORS, "color", 90, weight=1)
        self.dir_choice = self._choice(row, 2, "Direzione", list(DIRECTIONS.keys()), "direction", 120, weight=1)
        self.speed_choice = self._choice(row, 3, "Velocità", SPEEDS, "speed", 120, weight=1)
        self.zone_choice = self._choice(row, 4, "Zona", ZONES, "zone", 90, weight=1)

        box = self._field(row, 5, "")
        self._small_icon(box, GLYPH_CLEAR, "×", self._reset_filters).grid(row=1, column=0, pady=(2, 0))

        box = self._field(row, 6, "", last=True)
        self.run_start = button(box, tr("Avvia"), self.start, primary=True, width=104, height=FIELD_H)
        self.run_start.grid(row=1, column=0, pady=(2, 0), padx=(4, 6))
        self.run_stop = button(box, tr("Ferma"), self.stop, danger=True, width=84, height=FIELD_H,
                               text_color_disabled=theme.TEXT_FAINT)
        self.run_stop.grid(row=1, column=1, pady=(2, 0))
        self._paint_stop(False)
        self._paint_area()

    def _small_icon(self, parent, glyph: str, fallback: str, command) -> ctk.CTkButton:
        item = icon_button(parent, glyph, fallback, command, self.fonts, width=30)
        item.configure(height=FIELD_H)
        return item

    # ------------------------------------------------------------------ video

    def _build_video(self) -> None:
        area = self.video_area = ctk.CTkFrame(self, fg_color=theme.INPUT, corner_radius=0)
        area.grid(row=4, column=0, sticky="nsew")
        area.grid_columnconfigure(0, weight=1)
        area.grid_rowconfigure(0, weight=1)
        self.live = LiveView(area, placeholder=tr("Scegli la sorgente e premi Avvia (F5): qui compare il video "
                                                  "con il mirino sugli oggetti trovati"))
        self.live.grid(row=0, column=0, sticky="nsew")
        # avviso del match, sovrapposto al video in alto al centro
        self.alert_bar = ctk.CTkLabel(area, text="", height=30, corner_radius=4, font=self.fonts.bold,
                                      fg_color=theme.ACCENT_BG, text_color=theme.MATCH)

    def _build_details(self) -> None:
        """Match e registro, affiancati sotto il video: nascosti finche' non si preme Dettagli."""
        f = self.fonts
        panel = self.details = ctk.CTkFrame(self, fg_color=theme.PANEL, corner_radius=0, height=150)
        panel.grid(row=5, column=0, sticky="ew")
        panel.grid_propagate(False)
        panel.grid_columnconfigure(0, weight=3, uniform="d")
        panel.grid_columnconfigure(1, weight=2, uniform="d")
        panel.grid_rowconfigure(1, weight=1)
        head = ctk.CTkFrame(panel, fg_color="transparent", corner_radius=0)
        head.grid(row=0, column=0, sticky="ew", padx=(14, 6), pady=(8, 2))
        caption(head, tr("Match"), f, text_color=theme.TEXT_DIM).pack(side="left")
        self.match_count = ctk.CTkLabel(head, text="", font=f.tiny, text_color=theme.TEXT_FAINT, height=12)
        self.match_count.pack(side="left", padx=(8, 0))
        caption(panel, tr("Registro"), f, text_color=theme.TEXT_DIM).grid(row=0, column=1, sticky="w", padx=(6, 14),
                                                                    pady=(8, 2))
        self.match_box = ctk.CTkTextbox(panel, font=f.tiny, text_color=theme.TEXT_SOFT, state="disabled",
                                        wrap="none")
        self.match_box.grid(row=1, column=0, sticky="nsew", padx=(14, 6), pady=(0, 10))
        self.log_box = ctk.CTkTextbox(panel, font=f.tiny, text_color=theme.TEXT_DIM, state="disabled", wrap="word")
        self.log_box.grid(row=1, column=1, sticky="nsew", padx=(6, 14), pady=(0, 10))
        panel.grid_remove()

    def _build_status(self) -> None:
        """Una riga sotto il video: stato, avanzamento, contatori e comandi."""
        f = self.fonts
        bar = ctk.CTkFrame(self, fg_color=theme.PANEL, corner_radius=0, height=38)
        bar.grid(row=7, column=0, sticky="ew")
        bar.grid_propagate(False)
        bar.grid_columnconfigure(2, weight=1)
        bar.grid_rowconfigure(0, weight=1)

        self.run_dot = ctk.CTkLabel(bar, text="●", font=(theme.mono_font(), 13), text_color=theme.TEXT_FAINT)
        self.run_dot.grid(row=0, column=0, padx=(14, 6))
        self.run_state = ctk.CTkLabel(bar, text=tr("In attesa"), font=f.bold, text_color=theme.TEXT_SOFT, anchor="w")
        self.run_state.grid(row=0, column=1, sticky="w")
        self.progress = ctk.CTkProgressBar(bar, height=6)
        self.progress.grid(row=0, column=2, sticky="ew", padx=(14, 8))
        self.progress.set(0)
        self.progress_label = ctk.CTkLabel(bar, text="", font=f.mono, text_color=theme.TEXT_DIM, width=44,
                                           anchor="e")
        self.progress_label.grid(row=0, column=3)

        stats = ctk.CTkFrame(bar, fg_color="transparent", corner_radius=0)
        stats.grid(row=0, column=4, padx=(12, 6))
        self.stats: dict[str, ctk.CTkLabel] = {}
        for key, title, width in (("elapsed", "Posizione", 66), ("frames", "Fotogrammi", 84), ("fps", "Velocità", 62),
                                  ("matches", "Match", 34), ("clips", "Spezzoni", 34)):
            caption(stats, tr(title), f).pack(side="left", padx=(10, 5))
            value = ctk.CTkLabel(stats, text="—", font=f.mono, text_color=theme.TEXT_SOFT, anchor="w", width=width)
            value.pack(side="left")
            self.stats[key] = value

        self.open_folder_button = button(bar, tr("Cartella"), self._open_folder, height=26, width=76)
        self.open_folder_button.grid(row=0, column=5, padx=(6, 4))
        self.open_report_button = button(bar, tr("Rapporto"), self._open_report, height=26, width=78)
        self.open_report_button.grid(row=0, column=6, padx=(0, 4))
        self.details_button = button(bar, tr("Dettagli"), self._toggle_details, height=26, width=76)
        self.details_button.grid(row=0, column=7, padx=(0, 12))
        self.open_folder_button.configure(state="disabled")
        self.open_report_button.configure(state="disabled")

    def _build_footer(self) -> None:
        footer = ctk.CTkFrame(self, fg_color=theme.BG, corner_radius=0, height=24)
        footer.grid(row=9, column=0, sticky="ew")
        footer.grid_propagate(False)
        footer.grid_columnconfigure(0, weight=1)
        footer.grid_rowconfigure(0, weight=1)
        self.status_label = ctk.CTkLabel(footer, text=tr("Pronto."), font=self.fonts.small, text_color=theme.TEXT_SOFT,
                                         anchor="w")
        self.status_label.grid(row=0, column=0, sticky="ew", padx=(16, 8))
        self.engine_label = ctk.CTkLabel(footer, text="", font=self.fonts.tiny, text_color=theme.TEXT_DIM)
        self.engine_label.grid(row=0, column=1, sticky="e", padx=(0, 16))
        ctk.CTkLabel(footer, text=f"F1  {tr('manuale')}   ·   F5  {tr('avvia')}   ·   Esc  {tr('ferma')}   ·   "
                                  f"F6  {tr('dettagli')}",
                     font=self.fonts.tiny, text_color=theme.TEXT_FAINT).grid(row=0, column=2, sticky="e",
                                                                             padx=(0, 16))
        ctk.CTkLabel(footer, text=CREDITS, font=self.fonts.tiny, text_color=theme.TEXT_DIM).grid(
            row=0, column=3, sticky="e", padx=(0, 16))

    # ------------------------------------------------------------- comandi

    def _mode_chosen(self, mode: str) -> None:
        for name, row in self.source_rows.items():
            if name == mode:
                row.grid()
            else:
                row.grid_remove()
        self._refresh_source()

    @staticmethod
    def _valid_area(value) -> list[int] | None:
        try:
            left, top, width, height = (int(v) for v in value)
        except (TypeError, ValueError):
            return None
        return [left, top, width, height] if width >= 16 and height >= 16 else None

    def _paint_area(self) -> None:
        if self.area:
            left, top, width, height = self.area
            self.area_label.configure(text=f"  {width} × {height} px   ({left}, {top})", text_color=theme.TEXT_SOFT)
        else:
            self.area_label.configure(text="  " + tr("nessuna: premi Configura e traccia il rettangolo sul desktop"),
                                      text_color=theme.TEXT_DIM)

    def _configure_area(self) -> None:
        """Nasconde la finestra e fa tracciare il rettangolo sul desktop."""
        if self.worker is not None and self.worker.is_alive():
            return
        zoomed = self.state() == "zoomed"
        self.withdraw()                      # cosi' si puo' scegliere anche quello che la finestra copre

        def done(area) -> None:
            self.deiconify()
            if zoomed:
                self.state("zoomed")
            self.lift()
            self.focus_force()
            if area:
                self.area = [int(v) for v in area]
                self._paint_area()
                self._refresh_source()
                self.status(tr("Area di cattura: {w} × {h} pixel.", w=area[2], h=area[3]))

        def ask() -> None:
            try:
                AreaSelector(self, done, self.area)
            except tk.TclError as exc:
                done(None)
                message(self, "error", tr("Area"), str(exc), self.fonts)

        self.after(200, ask)                 # il tempo che la finestra sparisca dallo schermo

    def _paint_engine(self) -> None:
        model = self.model_choice.get()
        missing = "" if (MODELS_DIR / MODELS.get(model, "")).exists() else f"  ({tr('modello mancante')})"
        self.engine_label.configure(text=f"YOLOv8 {model.split()[0]}  ·  {self.device_choice.get()}{missing}",
                                    text_color=theme.ERR if missing else theme.TEXT_DIM)

    def _preset_chosen(self, name: str) -> None:
        cfg = PRESETS.get(name, PRESETS["Bilanciato"])
        manual = cfg["step"] is None
        if not manual:
            self.step_var.set(cfg["step"])
            self.conf_var.set(cfg["conf"])
        state = "normal" if manual else "disabled"
        self.step_slider.configure(state=state)
        self.conf_slider.configure(state=state)
        self._paint_sliders()
        self.status(tr("Preset {name}: {desc}.", name=tr(name), desc=tr(cfg["desc"])))

    def _paint_sliders(self) -> None:
        step = int(round(float(self.step_var.get())))
        self.step_value.configure(text=tr("1 su {n}", n=step) if step > 1 else tr("tutti"))
        self.conf_value.configure(text=f"{float(self.conf_var.get()):.2f}")

    def _reset_filters(self) -> None:
        for choice in (self.obj_choice, self.color_choice, self.dir_choice, self.speed_choice, self.zone_choice):
            choice.set(ANY)
        self.status(tr("Filtri azzerati: vengono segnalati tutti gli oggetti."))

    def _refresh_monitors(self) -> None:
        self.monitor_choice.set_values(engine.list_monitors())
        self._refresh_source()

    def _pick_video(self) -> None:
        path = filedialog.askopenfilename(title=tr("Seleziona il video"), parent=self,
                                          filetypes=[("Video", "*.mp4 *.avi *.mov *.mkv *.webm"),
                                                     (tr("Tutti"), "*.*")])
        if path:
            self.video_var.set(path)

    def _pick_outdir(self) -> None:
        path = filedialog.askdirectory(title=tr("Cartella degli spezzoni"), parent=self)
        if path:
            self.out_var.set(path)

    def _source_text(self) -> str:
        mode = self.mode_switch.get()
        if mode == MODE_FILE:
            return Path(self.video_var.get()).name
        if mode == MODE_AREA:
            return f"desktop · area {self.area[2]}×{self.area[3]}" if self.area else ""
        if mode == MODE_RTSP:
            host = self.rtsp_vars["host"].get().strip()
            if "://" in host:
                host = host.split("://", 1)[1].rsplit("@", 1)[-1].split("/", 1)[0]
            return f"rtsp · {host}" if host else ""
        return f"desktop · monitor {self.monitor_choice.get().split(':')[0]}"

    def _refresh_source(self) -> None:
        if not hasattr(self, "source_chip") or not hasattr(self, "rtsp_vars"):
            return
        source = self._source_text()
        self.source_chip.configure(text=_short(source, 34) if source else tr("nessuna"),
                                   text_color=theme.TEXT if source else theme.TEXT_DIM)

    def _toggle_details(self) -> None:
        self._details_shown = not self._details_shown
        if self._details_shown:
            self.details.grid()
        else:
            self.details.grid_remove()
        self.details_button.configure(fg_color=theme.ACCENT_BG if self._details_shown else theme.NEUTRAL,
                                      text_color=theme.ACCENT if self._details_shown else theme.TEXT)

    # -------------------------------------------------------------- analisi

    @staticmethod
    def _number(text: str, default: float, low: float, high: float) -> float:
        try:
            return min(high, max(low, float(str(text).replace(",", "."))))
        except ValueError:
            return default

    def start(self) -> None:
        if self.worker is not None and self.worker.is_alive():
            return
        f = self.fonts
        model_label = self.model_choice.get()
        model_path = MODELS_DIR / MODELS.get(model_label, "")
        if not model_path.exists():
            message(self, "error", tr("Modello mancante"),
                    tr("File non trovato:\n{path}\n\nMetti i modelli .onnx nella cartella models accanto "
                       "al programma.", path=model_path), f)
            return
        try:
            import onnxruntime  # noqa: F401
        except ImportError:
            message(self, "error", tr("Dipendenza mancante"),
                    tr("Manca {name}. Installa le dipendenze con:", name="onnxruntime")
                    + "\n\npip install -r requirements.txt", f)
            return

        mode = self.mode_switch.get()
        monitor_idx = 0
        source_label = ""
        if mode == MODE_FILE:
            source = self.video_var.get().strip()
            if not source or not Path(source).exists():
                message(self, "warning", "Video", tr("Seleziona un video valido."), f)
                return
        elif mode == MODE_RTSP:
            v = self.rtsp_vars
            if not v["host"].get().strip():
                message(self, "warning", tr("Stream RTSP"), tr("Scrivi l'indirizzo della telecamera nel campo Host."), f)
                return
            source, source_label = engine.rtsp_url(v["host"].get(), v["port"].get(), v["path"].get(),
                                                   v["user"].get().strip(), v["pass"].get())
        else:
            try:
                import mss  # noqa: F401
            except ImportError:
                message(self, "error", tr("Dipendenza mancante"),
                        tr("Manca {name}. Installa le dipendenze con:", name="mss")
                        + "\n\npip install -r requirements.txt", f)
                return
            try:
                monitor_idx = int(self.monitor_choice.get().split(":")[0].strip())
            except ValueError:
                monitor_idx = 0
            if mode == MODE_AREA:
                if not self.area:
                    message(self, "warning", tr("Area"), tr("Premi Configura e traccia sul desktop il rettangolo "
                                                            "da catturare."), f)
                    return
                source = "<desktop:area {}x{} @ {},{}>".format(self.area[2], self.area[3], *self.area[:2])
            else:
                source = f"<desktop:{monitor_idx}>"

        obj_it = self.obj_choice.get()
        device_label = self.device_choice.get()
        params = {
            "mode": mode, "source": source, "source_label": source_label or source,
            "area": list(self.area) if self.area else None,
            "monitor_idx": monitor_idx,
            "desktop_fps": self._number(self.dfps_var.get(), 15, 1, 60),
            "out_dir": self.out_var.get().strip() or DEFAULTS["out_dir"],
            "model_path": str(model_path),
            "device_label": device_label,
            "device_key": engine.DEVICE_OPTIONS.get(device_label, "auto"),
            "preset": self.preset_choice.get(),
            "frame_step": int(round(float(self.step_var.get()))),
            "conf": float(self.conf_var.get()),
            "obj_it": obj_it, "obj_aliases": None if obj_it == ANY else OBJECTS_IT_TO_EN.get(obj_it),
            "color": self.color_choice.get(),
            "direction_label": self.dir_choice.get(),
            "speed": self.speed_choice.get(),
            "zone": self.zone_choice.get(),
            "pre_sec": self._number(self.pre_var.get(), 2.0, 0, 60),
            "post_sec": self._number(self.post_var.get(), 3.0, 0, 60),
            "preview_size": self.live.size,     # lista aggiornata dalla tela: il motore riduce i fotogrammi
        }
        self._save_settings()

        self._clear_box(self.log_box)
        self._clear_box(self.match_box)
        self._match_count = 0
        self.match_count.configure(text="")
        self.progress.set(0)
        self.progress_label.configure(text="")
        for value in self.stats.values():
            value.configure(text="—", text_color=theme.TEXT_SOFT)
        self.live.clear()
        self.last_out_dir = params["out_dir"]
        self.last_report = None
        self._set_running(True)
        live = mode != MODE_FILE
        self._paint_state(tr("Analisi dal vivo") if live else tr("Analisi in corso"), "live" if live else "running")
        self.status(tr("Carico il modello…"))

        self.worker = engine.AnalysisWorker(params, self.msg_queue)
        self.worker.start()

    def stop(self) -> None:
        if self.worker and self.worker.is_alive() and not self.worker.stop_flag.is_set():
            self.worker.stop_flag.set()
            self.log("[INFO] " + tr("Arresto richiesto…"))
            self._paint_state(tr("Arresto: scrivo il rapporto…"), "waiting")

    def _paint_stop(self, enabled: bool) -> None:
        self.run_stop.configure(state="normal" if enabled else "disabled",
                                border_color=theme.ERR if enabled else theme.BORDER)

    def _set_running(self, running: bool) -> None:
        self.run_start.configure(state="disabled" if running else "normal")
        self._paint_stop(running)
        self.mode_switch.set_enabled(not running)
        self.language_choice.configure(state="disabled" if running else "normal")
        if running:
            self.open_folder_button.configure(state="disabled")
            self.open_report_button.configure(state="disabled")

    def _paint_state(self, text: str, state: str) -> None:
        color = STATE_COLORS.get(state, theme.TEXT_FAINT)
        self.run_state.configure(text=text)
        self.run_dot.configure(text_color=color)
        short = {"idle": tr("Pronto"), "running": tr("In analisi"), "live": tr("Dal vivo"), "waiting": tr("Arresto…"),
                 "done": tr("Completato"), "stopped": tr("Fermato"), "failed": tr("Errore")}.get(state, text)
        self.state_label.configure(text=short)
        self.state_dot.configure(text_color=color)

    def _poll_queue(self) -> None:
        last_frame = None
        try:
            while True:
                msg = self.msg_queue.get_nowait()
                kind = msg[0]
                if kind == "log":
                    self.log(msg[1])
                elif kind == "status":
                    self.status(str(msg[1])[:160])
                elif kind == "stats":
                    self._show_stats(msg[1])
                elif kind == "frame":
                    last_frame = msg[1]          # si mostra solo l'ultimo arrivato
                elif kind == "match":
                    self._add_match(msg[1])
                elif kind == "alert":
                    self._show_alert(msg[1])
                elif kind == "done":
                    self._done(msg[1])
        except queue.Empty:
            pass
        if last_frame is not None:
            self.live.show(last_frame)
        self.after(33, self._poll_queue)

    def _show_stats(self, s: dict) -> None:
        if s.get("final"):
            self.last_report = s.get("report")
            self.progress_label.configure(text="100%")
            self.stats["matches"].configure(text=str(s.get("matches", 0)))
            self.stats["clips"].configure(text=str(s.get("clips", 0)))
            return
        if s.get("live"):
            if self.progress.cget("mode") != "indeterminate":
                self.progress.configure(mode="indeterminate")
                self.progress.start()
            self.progress_label.configure(text="LIVE")
            self.stats["frames"].configure(text=str(s["frame"]))
        else:
            self.progress.set(s["pct"])
            self.progress_label.configure(text=f"{s['pct'] * 100:.0f}%")
            self.stats["frames"].configure(text=f"{s['frame']}/{s['total']}")
        self.stats["elapsed"].configure(text=s["elapsed"])
        self.stats["fps"].configure(text=f"{s['fps']:.1f} fps")
        self.stats["matches"].configure(text=str(s["matches"]),
                                        text_color=theme.MATCH if s["matches"] else theme.TEXT_SOFT)
        self.stats["clips"].configure(text=str(s["clips"]))

    def _add_match(self, e: dict) -> None:
        self._match_count += 1
        self.match_count.configure(text=str(self._match_count))
        speed = tr(e["speed"]) if e["speed"] != "-" else "-"
        line = (f"{e['ts']}   {tr(e['label']):<18} ID{e['id']:<5} {tr('colore')} {tr(e['color']):<10} "
                f"{tr('velocità')} {speed:<22} {tr('zona')} {tr(e['zone'])}")
        self._append(self.match_box, line, MATCH_MAX)

    def _show_alert(self, text: str) -> None:
        self.alert_bar.configure(text=f"   MATCH  ·  {text}   ")
        self.alert_bar.place(relx=0.5, y=12, anchor="n")
        self.alert_bar.lift()
        if self._alert_job is not None:
            self.after_cancel(self._alert_job)
        self._alert_job = self.after(1500, self._clear_alert)

    def _clear_alert(self) -> None:
        self._alert_job = None
        self.alert_bar.place_forget()

    def _done(self, out_dir: str | None) -> None:
        stopped = self.worker is not None and self.worker.stop_flag.is_set()
        self.worker = None
        if self.progress.cget("mode") == "indeterminate":
            self.progress.stop()
            self.progress.configure(mode="determinate")
        self.progress.set(1.0 if out_dir and not stopped else self.progress.get())
        self._set_running(False)
        if out_dir:
            self._paint_state(tr("Fermata, rapporto scritto") if stopped else tr("Completata"),
                              "stopped" if stopped else "done")
            self.status(tr("Spezzoni e rapporto in {path}", path=out_dir))
            self.open_folder_button.configure(state="normal")
            if self.last_report:
                self.open_report_button.configure(state="normal")
        else:
            self._paint_state(tr("Errore: vedi il registro"), "failed")
            self.status(tr("Analisi non riuscita: apri Dettagli (F6) per il registro."))
            if not self._details_shown:
                self._toggle_details()
        if self._close_when_done:
            self._really_close()

    def _open_folder(self) -> None:
        if self.last_out_dir:
            self._open(Path(self.last_out_dir))

    def _open_report(self) -> None:
        if self.last_report:
            self._open(Path(self.last_report))

    def _open(self, path: Path) -> None:
        try:
            if sys.platform == "win32":
                os.startfile(str(path))  # noqa: S606
            else:
                import subprocess

                subprocess.Popen(["open" if sys.platform == "darwin" else "xdg-open", str(path)])
        except OSError as exc:
            message(self, "error", tr("Apertura"), str(exc), self.fonts)

    # ----------------------------------------------------------- registro

    def status(self, text: str) -> None:
        if hasattr(self, "status_label"):
            self.status_label.configure(text=text)

    def log(self, text: str) -> None:
        self._append(self.log_box, text, LOG_MAX)

    @staticmethod
    def _append(box: ctk.CTkTextbox, line: str, limit: int) -> None:
        box.configure(state="normal")
        box.insert("end", line + "\n")
        lines = int(box.index("end-1c").split(".")[0])
        if lines > limit:
            box.delete("1.0", f"{lines - limit}.0")
        box.see("end")
        box.configure(state="disabled")

    @staticmethod
    def _clear_box(box: ctk.CTkTextbox) -> None:
        box.configure(state="normal")
        box.delete("1.0", "end")
        box.configure(state="disabled")

    # ------------------------------------------------------------ finestra

    def _save_settings(self) -> None:
        c = self.config_store
        if self.state() == "normal":
            c.set("geometry", self.geometry())
        c.set("mode", self.mode_switch.get())
        c.set("video", self.video_var.get())
        c.set("out_dir", self.out_var.get())
        c.set("desktop_fps", self._number(self.dfps_var.get(), 15, 1, 60))
        c.set("area", self.area)
        c.set("rtsp_user", self.rtsp_vars["user"].get().strip())
        c.set("rtsp_pass", secret.protect(self.rtsp_vars["pass"].get()))
        c.set("rtsp_host", self.rtsp_vars["host"].get().strip())
        c.set("rtsp_port", int(self._number(self.rtsp_vars["port"].get(), RTSP_PORT, 1, 65535)))
        c.set("rtsp_path", self.rtsp_vars["path"].get().strip())
        c.set("pre_sec", self._number(self.pre_var.get(), 2.0, 0, 60))
        c.set("post_sec", self._number(self.post_var.get(), 3.0, 0, 60))
        c.set("model", self.model_choice.get())
        c.set("device", self.device_choice.get())
        c.set("preset", self.preset_choice.get())
        c.set("step", int(round(float(self.step_var.get()))))
        c.set("conf", round(float(self.conf_var.get()), 2))
        c.set("object", self.obj_choice.get())
        c.set("color", self.color_choice.get())
        c.set("direction", self.dir_choice.get())
        c.set("speed", self.speed_choice.get())
        c.set("zone", self.zone_choice.get())
        c.set("details", self._details_shown)
        c.set("language", language())
        c.save()

    def _on_close(self) -> None:
        if self.worker is not None and self.worker.is_alive():
            # si ferma l'analisi, si lascia scrivere il rapporto e poi si chiude
            self._close_when_done = True
            self.stop()
            self.status(tr("Scrivo il rapporto, poi MoveSpotter si chiude…"))
            return
        self._really_close()

    def _really_close(self) -> None:
        self._save_settings()
        self.destroy()


def _short(text: str, limit: int) -> str:
    return text if len(text) <= limit else text[:limit - 1] + "…"


def run(source: str | None = None) -> None:
    App(source).mainloop()
