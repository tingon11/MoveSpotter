# MoveSpotter — ricerca di oggetti in movimento nei video.  Copyright (C) 2026 Andrea Cumini <andrea@osintinfo.net>
"""MoveSpotter - punto di ingresso.

Cerca in un video, o sul desktop dal vivo, gli oggetti in movimento che
corrispondono ai filtri e ne salva gli spezzoni con un rapporto.

    python MoveSpotter.py [video]
"""

from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def _fail(message: str) -> int:
    """Segnala un avvio impossibile anche senza console."""
    if sys.stderr is not None:
        print(message, file=sys.stderr)
    if sys.platform == "win32":
        import ctypes

        ctypes.windll.user32.MessageBoxW(None, message, "MoveSpotter", 0x10)
    return 1


def main() -> int:
    try:
        from movespotter.app import run
    except ImportError as exc:  # pragma: no cover - ambiente incompleto
        return _fail(f"Impossibile avviare l'interfaccia: {exc}\n\n"
                     "Installa le dipendenze con:\n    python -m pip install -r requirements.txt")
    run(sys.argv[1] if len(sys.argv) > 1 else None)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
