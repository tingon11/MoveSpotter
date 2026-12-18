# MoveSpotter — ricerca di oggetti in movimento nei video.  Copyright (C) 2026 Andrea Cumini <andrea@osintinfo.net>
"""Traduzioni dell'interfaccia (stesso sistema e stesse lingue di PCSnex).

I testi nel codice sono in italiano e passano da tr():

    tr("Avvia")                              -> "Start" in inglese
    tr("Preset {name}: {desc}.", name=...)   -> segnaposto con str.format

Le traduzioni stanno in i18n_strings.py (una riga per testo, una colonna per lingua).
Se un testo non e' tradotto si usa l'italiano. Anche le voci dei menu (oggetti, colori,
direzioni...) restano in italiano nel codice e in config.json: si traducono solo a schermo.
"""
from __future__ import annotations

import sys

from .i18n_strings import ORDER, STRINGS

LANGUAGES = {
    "it": "Italiano", "en": "English", "de": "Deutsch", "fr": "Français", "es": "Español",
    "nl": "Nederlands", "pl": "Polski", "el": "Ελληνικά", "sq": "Shqip",
}
# lingua di Windows (identificatore primario) -> codice
_WINDOWS = {0x10: "it", 0x09: "en", 0x07: "de", 0x0C: "fr", 0x0A: "es", 0x13: "nl", 0x15: "pl", 0x08: "el",
            0x1C: "sq"}
_current = "it"


def set_language(code: str) -> None:
    global _current
    _current = code if code in LANGUAGES else "it"


def language() -> str:
    return _current


def system_language() -> str:
    """Lingua dell'interfaccia di Windows, se e' tra quelle del programma; altrimenti inglese."""
    if sys.platform == "win32":
        try:
            import ctypes

            return _WINDOWS.get(ctypes.windll.kernel32.GetUserDefaultUILanguage() & 0x3FF, "en")
        except (OSError, AttributeError):
            pass
    return "en"


def tr(text: str, **kw) -> str:
    if _current != "it":
        row = STRINGS.get(text)
        if row:
            t = row[ORDER.index(_current)]
            if t:
                text = t
    return text.format(**kw) if kw else text
