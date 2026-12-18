# MoveSpotter — ricerca di oggetti in movimento nei video.  Copyright (C) 2026 Andrea Cumini <andrea@osintinfo.net>
"""Password dello stream in config.json: cifrata con la protezione dati di Windows (DPAPI).

La chiave e' legata all'utente di Windows: il file copiato su un altro PC o letto da un altro
utente non rivela la password. Fuori da Windows la password non si salva.
"""

from __future__ import annotations

import base64
import ctypes
import sys

PREFIX = "dpapi:"


class _Blob(ctypes.Structure):
    _fields_ = [("size", ctypes.c_ulong), ("data", ctypes.POINTER(ctypes.c_char))]


def _crypt(data: bytes, protect: bool) -> bytes | None:
    if sys.platform != "win32":
        return None
    try:
        buffer = ctypes.create_string_buffer(data, len(data))
        source = _Blob(len(data), ctypes.cast(buffer, ctypes.POINTER(ctypes.c_char)))
        result = _Blob()
        call = ctypes.windll.crypt32.CryptProtectData if protect else ctypes.windll.crypt32.CryptUnprotectData
        if not call(ctypes.byref(source), None, None, None, None, 0, ctypes.byref(result)):
            return None
        try:
            return ctypes.string_at(result.data, result.size)
        finally:
            ctypes.windll.kernel32.LocalFree(result.data)
    except (OSError, AttributeError, ValueError):
        return None


def protect(password: str) -> str:
    """Testo da salvare: vuoto se la password e' vuota o non si puo' cifrare."""
    if not password:
        return ""
    data = _crypt(password.encode("utf-8"), True)
    return PREFIX + base64.b64encode(data).decode("ascii") if data else ""


def reveal(stored: str) -> str:
    """La password salvata con protect(); vuoto se non si riesce a leggerla."""
    if not isinstance(stored, str) or not stored.startswith(PREFIX):
        return ""
    try:
        data = _crypt(base64.b64decode(stored[len(PREFIX):]), False)
        return data.decode("utf-8") if data else ""
    except (ValueError, UnicodeDecodeError):
        return ""
