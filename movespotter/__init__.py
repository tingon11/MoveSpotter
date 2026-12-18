# MoveSpotter — ricerca di oggetti in movimento nei video.  Copyright (C) 2026 Andrea Cumini <andrea@osintinfo.net>
"""MoveSpotter - cerca nei video, o sul desktop dal vivo, gli oggetti in movimento che
corrispondono ai filtri (tipo, colore, direzione, velocita', zona) e ne salva gli spezzoni.

Rilevamento con YOLOv8 (ONNX) e tracciamento ByteTrack; ogni analisi si chiude con
un rapporto testuale dei match.
"""

__version__ = "1.1.0"
APP_NAME = "MoveSpotter"
AUTHOR = "Andrea Cumini"
AUTHOR_EMAIL = "andrea@osintinfo.net"
AUTHOR_URL = "www.osintinfo.net"
# Dicitura di paternita', mostrata nel piede della finestra.
CREDITS = f"{AUTHOR} - {AUTHOR_EMAIL} - {AUTHOR_URL}"
COPYRIGHT = f"Copyright (C) 2026 {AUTHOR}"
