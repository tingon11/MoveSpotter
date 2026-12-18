# MoveSpotter — ricerca di oggetti in movimento nei video.  Copyright (C) 2026 Andrea Cumini <andrea@osintinfo.net>
"""Compila MoveSpotter in un unico eseguibile Windows.

    .venv\\Scripts\\python.exe scripts\\build_exe.py           dist/MoveSpotter.exe
    .venv\\Scripts\\python.exe scripts\\build_exe.py --zip     + dist/MoveSpotter-<versione>-windows-x64.zip
                                                              (exe, modelli, LICENSE, NOTICE e licenze)
    .venv\\Scripts\\python.exe scripts\\build_exe.py --zip-only  solo lo zip, con l'exe gia' compilato

Un solo eseguibile, senza console, con icona «MS» e proprieta' del file. Dentro ci sono
Python, NumPy, OpenCV (headless), ONNX Runtime DirectML e il logo. Niente PyTorch: il
rilevamento gira con ONNX Runtime, che nello stesso pacchetto ha la GPU di qualsiasi
marca (DirectX 12: NVIDIA, AMD, Intel) e la CPU come riserva.

I modelli (models/*.onnx, ~100 MB l'uno) restano fuori dall'exe: il programma li cerca
nella cartella models/ accanto a se'. Con --zip finiscono nello zip insieme all'exe.
"""

from __future__ import annotations

import importlib.util
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from movespotter import APP_NAME, AUTHOR, COPYRIGHT, __version__  # noqa: E402

ASSETS = ROOT / "movespotter" / "assets"
ICON = ASSETS / "movespotter.ico"
MODELS = ROOT / "models"
MANUALS = ROOT / "docs" / "manual"
BUILD = ROOT / "build"
DIST = ROOT / "dist"
EXE = DIST / f"{APP_NAME}.exe"
ZIP = DIST / f"{APP_NAME}-{__version__}-windows-x64.zip"

# Moduli che non servono e che PyInstaller trascinerebbe dentro se presenti nel virtualenv.
EXCLUDE = (
    "torch", "torchvision", "ultralytics", "onnx", "lap", "scipy", "pandas", "matplotlib",
    "sympy", "IPython", "jupyter", "notebook", "pytest", "setuptools", "pkg_resources",
    "tkinter.test", "unittest", "pydoc", "PyQt5", "PySide6", "charset_normalizer", "requests", "urllib3",
)

VERSION_INFO = """\
VSVersionInfo(
  ffi=FixedFileInfo(
    filevers={numbers}, prodvers={numbers},
    mask=0x3f, flags=0x0, OS=0x40004, fileType=0x1, subtype=0x0, date=(0, 0),
  ),
  kids=[
    StringFileInfo([StringTable('040904B0', [
      StringStruct('CompanyName', {author!r}),
      StringStruct('FileDescription', {description!r}),
      StringStruct('FileVersion', {version!r}),
      StringStruct('InternalName', {name!r}),
      StringStruct('LegalCopyright', {copyright!r}),
      StringStruct('OriginalFilename', {exe!r}),
      StringStruct('ProductName', {name!r}),
      StringStruct('ProductVersion', {version!r}),
    ])]),
    VarFileInfo([VarStruct('Translation', [0x0409, 1200])]),
  ],
)
"""


def version_file() -> Path:
    parts = [int(p) for p in __version__.split(".")[:4] if p.isdigit()]
    numbers = tuple(parts + [0] * (4 - len(parts)))
    BUILD.mkdir(parents=True, exist_ok=True)
    path = BUILD / "version_info.txt"
    path.write_text(VERSION_INFO.format(
        numbers=numbers, author=AUTHOR, description=f"{APP_NAME} - moving object finder",
        version=__version__, name=APP_NAME, copyright=COPYRIGHT, exe=EXE.name), encoding="utf-8")
    return path


def check_environment() -> None:
    if importlib.util.find_spec("PyInstaller") is None:
        sys.exit("PyInstaller non presente:  .venv\\Scripts\\python.exe -m pip install pyinstaller")
    if not ICON.is_file():
        sys.exit(f"Icona mancante: {ICON}")
    import onnxruntime as ort

    providers = ort.get_available_providers()
    if "DmlExecutionProvider" not in providers:
        sys.exit("Nel virtualenv c'e' un onnxruntime senza DirectML: l'exe andrebbe solo su CPU.\n"
                 "    .venv\\Scripts\\python.exe -m pip uninstall -y onnxruntime onnxruntime-gpu\n"
                 "    .venv\\Scripts\\python.exe -m pip install onnxruntime-directml")
    print(f"onnxruntime {ort.__version__}: {', '.join(providers)}")


def build() -> None:
    check_environment()
    argv = [
        sys.executable, "-m", "PyInstaller",
        "--noconfirm", "--clean",
        "--onefile", "--windowed",
        "--name", APP_NAME,
        "--icon", str(ICON),
        "--version-file", str(version_file()),
        "--add-data", f"{ASSETS};movespotter/assets",
        "--collect-data", "customtkinter",
        # DLL di ONNX Runtime e DirectML.dll
        "--collect-binaries", "onnxruntime",
        "--hidden-import", "PIL._tkinter_finder",
        "--distpath", str(DIST),
        "--workpath", str(BUILD),
        "--specpath", str(BUILD),
    ]
    # manuali: una cartella per lingua (MANUAL.md e screenshot)
    manuals = [d for d in sorted(MANUALS.iterdir()) if (d / "MANUAL.md").is_file()] if MANUALS.is_dir() else []
    if not manuals:
        sys.exit(f"Mancano i manuali in {MANUALS}")
    for folder in manuals:
        argv += ["--add-data", f"{folder};docs/manual/{folder.name}"]
    for name in EXCLUDE:
        argv += ["--exclude-module", name]
    argv.append(str(ROOT / "MoveSpotter.py"))
    code = subprocess.call(argv, cwd=ROOT)
    if code != 0:
        sys.exit(code)
    print(f"\n{EXE}  ({EXE.stat().st_size / 1024 / 1024:.1f} MB)")


# Componenti dentro l'eseguibile: distribuzione, licenza, file in piu' presi dalla cartella del pacchetto.
BUNDLED = (
    ("customtkinter", "MIT (ships the Roboto fonts, Apache-2.0)", ()),
    ("darkdetect", "BSD-3-Clause", ()),
    ("packaging", "Apache-2.0 OR BSD-2-Clause", ()),
    ("pillow", "MIT-CMU", ()),
    ("numpy", "BSD-3-Clause (bundled components under 0BSD, MIT, Zlib and CC0-1.0)", ()),
    ("opencv-python-headless", "Apache-2.0; the FFmpeg library it ships (opencv_videoio_ffmpeg*.dll) is under "
                               "the LGPL-2.1: see LICENSE-3RD-PARTY.txt", ()),
    ("onnxruntime-directml", "MIT; ships Microsoft's DirectML.dll under the DirectML redistributable terms",
     ("onnxruntime/LICENSE", "onnxruntime/ThirdPartyNotices.txt")),
    ("mss", "MIT", ()),
    ("typing_extensions", "PSF-2.0", ()),
)
ZIP_FILES = ("LICENSE", "NOTICE", "TERMS.md", "THIRD_PARTY_LICENSES.md", "README.md")
LICENSE_NAMES = ("LICENSE", "LICENCE", "COPYING", "NOTICE", "AUTHORS")


def license_files(dist, extra: tuple[str, ...]) -> list[tuple[Path, str]]:
    """File di licenza di un pacchetto installato: (percorso, nome nello zip)."""
    found: list[tuple[Path, str]] = []
    for file in dist.files or []:
        path = Path(str(file))
        inside_info = ".dist-info" in path.parts[0] if path.parts else False
        if inside_info and path.name.upper().startswith(LICENSE_NAMES):
            # il percorso sotto <dist-info>/licenses/ resta: NumPy ha molti file con lo stesso nome
            parts = path.parts[2:] if len(path.parts) > 2 and path.parts[1] == "licenses" else path.parts[1:]
            found.append((Path(dist.locate_file(file)), "/".join(parts)))
    site = Path(dist.locate_file(""))
    for name in extra:
        if (site / name).is_file():
            found.append((site / name, Path(name).name))
    if not found:
        sys.exit(f"Nessun file di licenza trovato per {dist.metadata['Name']}: controlla il pacchetto a mano.")
    return found


def make_zip() -> None:
    """Zip di rilascio: exe, modelli con la loro licenza, documenti e licenze delle librerie."""
    import importlib.metadata
    import platform

    for name in ZIP_FILES + ("models/LICENSE", "models/NOTICE.md"):
        if not (ROOT / name).is_file():
            sys.exit(f"Manca {name}: lo zip non si puo' distribuire senza.")
    items = []
    for name, license_name, extra in BUNDLED:
        dist = importlib.metadata.distribution(name)
        items.append((dist.metadata["Name"], dist.version, license_name, license_files(dist, extra)))
    python_license = Path(sys.base_prefix) / "LICENSE.txt"
    if not python_license.is_file():
        sys.exit(f"Manca la licenza di Python: {python_license}")
    items.append(("Python", platform.python_version(), "PSF-2.0 (includes the Tcl/Tk and OpenSSL licenses)",
                  [(python_license, "LICENSE.txt")]))

    readme = ("Third-party software inside MoveSpotter.exe\n"
              "==========================================\n\n"
              "Each component stays under its own license; the files are in the folder with its name.\n"
              "See also THIRD_PARTY_LICENSES.md and, for the models, models/NOTICE.md.\n\n"
              + "\n\n".join(f"{n} {v}\n  License: {lic}\n  Files:   {n}/" for n, v, lic, _f in items) + "\n")
    with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.write(EXE, EXE.name)
        for name in ZIP_FILES:
            zf.write(ROOT / name, name)
        for model in sorted(MODELS.glob("*.onnx")):
            zf.write(model, f"models/{model.name}", zipfile.ZIP_STORED)   # gia' compatti: non si comprimono
        zf.write(MODELS / "LICENSE", "models/LICENSE")
        zf.write(MODELS / "NOTICE.md", "models/NOTICE.md")
        zf.writestr("licenses/README.txt", readme)
        for n, _v, _lic, files in items:
            for path, relative in files:
                zf.write(path, f"licenses/{n}/{relative}")
    print(f"{ZIP}  ({ZIP.stat().st_size / 1024 / 1024:.1f} MB)")


if __name__ == "__main__":
    if "--zip-only" not in sys.argv:
        build()
    if "--zip" in sys.argv or "--zip-only" in sys.argv:
        make_zip()
