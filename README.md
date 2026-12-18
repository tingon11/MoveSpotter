# MoveSpotter

Finds, in a video or on the live desktop, the **moving objects that match
your filters** — type, colour, direction, speed, zone of the frame — and
saves a short clip of every match, with a few seconds before and after. Every
analysis ends with a text report of the matches.

**Author: Andrea Cumini — [www.osintinfo.net](https://www.osintinfo.net) — andrea@osintinfo.net**

Detection uses the **YOLOv8m** model in ONNX format, run by **ONNX Runtime**
with DirectML: the same program uses the GPU of any brand (NVIDIA, AMD,
Intel, integrated ones included, through DirectX 12) and falls back to the
CPU when there is none. It needs neither PyTorch nor the Ultralytics package.
The interface is written in Python with **customtkinter**.

## Use

1. Choose the source with the four small tabs at the top:
   - **File video** — a video file;
   - **Desktop (live)** — a whole monitor, watched live;
   - **Desktop (area)** — only a rectangle of the desktop: press **Configura**
     and drag it on the screen;
   - **Stream RTSP** — an IP camera: login, password, host, port and stream
     path (a complete `rtsp://…` address can be pasted in the host field).
     The password is saved encrypted with Windows data protection.
2. Choose the output folder and how many seconds to keep before and after a
   match.
3. Set the filters (object, colour, direction, speed, zone) or leave them on
   "qualsiasi" to get every object.
4. Press **Avvia** (F5). The video fills the window and a reticle marks every
   matching object; **Ferma** (Esc) stops and writes the report. **Dettagli**
   (F6) opens the list of matches and the log.

The first start asks for the language and then shows the terms of use
(software provided "as is", no warranty, no liability) in that language: the
program opens only after they are accepted. The same text is in `TERMS.md`.

The interface is available in Italian, English, German, French, Spanish,
Dutch, Polish, Greek and Albanian: the menu at the top right changes the
language at any time. The names above
are the Italian ones. **Manuale** (F1) opens the illustrated user manual in
the chosen language.

Clips are saved as `<video name>_match_001.mp4`, `_002`…, next to
`<video name>_match_report.txt`. Live sources use `desktop_`, `area_` or
`rtsp_` followed by date and time instead of the video name.

## Run from source

Windows 10/11, Python 3.12.

```
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe MoveSpotter.py
```

The three models must be in the `models` folder.

## Build the executable

```
.venv\Scripts\python.exe scripts\build_exe.py          dist\MoveSpotter.exe
.venv\Scripts\python.exe scripts\build_exe.py --zip    + release zip with models and licenses
```

The user manuals in `docs/manual/<language>/` (text and screenshots) are
bundled in the executable.

The executable is a single file (about 100 MB). The models stay outside it,
in a `models` folder next to the exe.

## Licenses

MoveSpotter is made of parts under different licenses. In short:

| Part | License | Where |
| --- | --- | --- |
| MoveSpotter (source code, executable, logo) | **GNU GPL version 3** with additional terms: author attribution, marking of modified versions, name and logo | [`LICENSE`](LICENSE), [`NOTICE`](NOTICE) |
| Detection models (`models/*.onnx`), YOLOv8m by Ultralytics | **GNU AGPL version 3** | [`models/LICENSE`](models/LICENSE), [`models/NOTICE.md`](models/NOTICE.md) |
| Libraries inside the executable (Python, CustomTkinter, Pillow, NumPy, OpenCV with FFmpeg, ONNX Runtime with DirectML, mss…) | each its own: MIT, BSD, Apache-2.0, PSF, LGPL-2.1, Microsoft redistributable terms | [`THIRD_PARTY_LICENSES.md`](THIRD_PARTY_LICENSES.md), `licenses` folder of the release zip |

What this means in practice:

- **You may use, copy, modify and redistribute MoveSpotter**, also
  commercially, as long as you pass on the same rights: keep `LICENSE` and
  `NOTICE`, give the source code to whoever receives the program, and release
  your modified versions under the GPL version 3.
- **Attribution.** The line "Andrea Cumini - andrea@osintinfo.net -
  www.osintinfo.net" must stay legible in the source files, in the
  documentation and in the status bar of the window. A modified version must
  say it is modified and must use a different name and logo.
- **The models are a separate work.** They are ONNX exports of Ultralytics'
  YOLOv8m and remain under the AGPL version 3: keep `models/LICENSE` and
  `models/NOTICE.md` with them and keep the attribution to Ultralytics. The
  GPL version 3 (section 13) allows the program and the models to be
  distributed together. If you offer a modified version as a network service,
  the AGPL asks you to offer its source to the users of that service. For a
  closed-source product Ultralytics sells an Enterprise License.
- **The font is not included.** The logo and the icon are images set in
  Panchang (Indian Type Foundry); the font file is not distributed.
- **No warranty**, as stated in the licenses.

This section is a summary, not legal advice: the license texts are what
counts.
