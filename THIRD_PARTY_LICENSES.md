# Third-party software and models

MoveSpotter itself is © 2026 Andrea Cumini and is released under the
**GNU General Public License, version 3**, with the additional terms in
[`NOTICE`](NOTICE) (author attribution, marking of modified versions, name and
logo). The full text is in [`LICENSE`](LICENSE).

Everything listed below is made by other people and stays under its own
license. The release archive contains the license files of each component in
the `licenses` folder, copied from the packages the executable was built
from, together with their exact versions (`licenses/README.txt`).

## Detection models (distributed in `models/`)

| Component | Author | License |
| --- | --- | --- |
| YOLOv8m, ONNX exports at 320, 480 and 640 px | Ultralytics Inc. | **AGPL-3.0** |

The models are separate data files, not part of the executable. Origin, how
they were exported and what the license requires are in
[`models/NOTICE.md`](models/NOTICE.md); the license text is in
[`models/LICENSE`](models/LICENSE).

## Libraries inside the executable

| Component | Used for | License |
| --- | --- | --- |
| [Python](https://www.python.org) 3.12 (interpreter and standard library) | runtime | PSF-2.0 |
| [Tcl/Tk](https://www.tcl.tk) (ships with Python) | windows and widgets | Tcl/Tk license (BSD-style) |
| [OpenSSL](https://www.openssl.org) (ships with Python) | part of the Python runtime | Apache-2.0 |
| [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter) | interface | MIT |
| Roboto fonts (inside CustomTkinter) | fallback interface font | Apache-2.0 |
| [darkdetect](https://github.com/albertosottile/darkdetect) | dependency of CustomTkinter | BSD-3-Clause |
| [packaging](https://github.com/pypa/packaging) | dependency of CustomTkinter | Apache-2.0 OR BSD-2-Clause |
| [Pillow](https://python-pillow.org) | images in the interface | MIT-CMU |
| [NumPy](https://numpy.org) | arrays, tracking | BSD-3-Clause (bundled components under 0BSD, MIT, Zlib and CC0-1.0) |
| [OpenCV](https://opencv.org) (`opencv-python-headless`) | video reading and writing, drawing | Apache-2.0 |
| FFmpeg library inside OpenCV (`opencv_videoio_ffmpeg*.dll`) | video decoding and encoding | LGPL-2.1-or-later |
| Other libraries inside OpenCV | see its `LICENSE-3RD-PARTY.txt` | various permissive licenses |
| [ONNX Runtime](https://onnxruntime.ai) (`onnxruntime-directml`) | runs the models on CPU and GPU | MIT (third-party notices in its `ThirdPartyNotices.txt`) |
| DirectML (`DirectML.dll`, inside `onnxruntime-directml`) | GPU acceleration on DirectX 12 | Microsoft DirectML redistributable license terms |
| [mss](https://github.com/BoboTiG/python-mss) | desktop capture | MIT |
| [typing_extensions](https://github.com/python/typing_extensions) | dependency of ONNX Runtime | PSF-2.0 |
| Microsoft Visual C++ runtime (`vcruntime140*.dll`, `msvcp140*.dll`) | required by the libraries above | Microsoft redistributable terms |
| [PyInstaller](https://pyinstaller.org) bootloader | starts the executable | GPL-2.0-or-later with a special exception that allows any license for the bundled program |

Notes:

- **FFmpeg (LGPL).** The FFmpeg library is an unmodified, separate DLL that
  ships inside the `opencv-python-headless` package. Its source code is
  available from <https://ffmpeg.org> and from the OpenCV project
  (<https://github.com/opencv/opencv_3rdparty>).
- **DirectML.** `DirectML.dll` is Microsoft's redistributable, included
  unmodified as it comes in the `onnxruntime-directml` package
  (<https://www.nuget.org/packages/Microsoft.AI.DirectML>).
- **No PyTorch, no Ultralytics package.** The executable does not contain
  them: the models are run directly by ONNX Runtime.

## Not included

- **Panchang** (typeface by Indian Type Foundry, from Fontshare) is used only
  to draw the logo and the icon. The program ships the finished images
  (`logo.png`, `movespotter.ico`); the font file is not distributed.
- The **ByteTrack** project: the tracker in `movespotter/detector.py` is an
  original implementation of the same idea and contains none of its code.

## Compatibility in short

All the library licenses above are permissive or LGPL and can be combined
with a GPL-3.0 program. The models are AGPL-3.0: section 13 of the GPL
version 3 allows a GPL-3.0 program to be combined and distributed with
AGPL-3.0 material, each part keeping its own license. Anyone who receives
MoveSpotter must be able to get its source code, as the GPL requires.

This file is a summary for convenience and is not legal advice; the license
texts are what counts.
