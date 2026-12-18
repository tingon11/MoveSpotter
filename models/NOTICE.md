# Detection models — license and origin

The files in this folder are **not** part of the MoveSpotter source code and
are **not** under MoveSpotter's license. They are distributed under the
**GNU Affero General Public License, version 3 (AGPL-3.0)**. The full text of
that license is in the file [`LICENSE`](LICENSE) in this folder and at
<https://www.gnu.org/licenses/agpl-3.0.html>.

| File | Input size | What it is |
| --- | --- | --- |
| `yolov8m_320.onnx` | 320 × 320 | YOLOv8m, exported to ONNX |
| `yolov8m_480.onnx` | 480 × 480 | YOLOv8m, exported to ONNX |
| `yolov8m_640.onnx` | 640 × 640 | YOLOv8m, exported to ONNX |

## Origin and attribution

- **Model:** YOLOv8m (object detection), trained by Ultralytics on the COCO
  dataset (80 classes).
- **Author and copyright holder:** Ultralytics Inc. —
  <https://www.ultralytics.com>
- **Original project and source code:** <https://github.com/ultralytics/ultralytics>
- **Original weights:** `yolov8m.pt`, published by Ultralytics in the
  releases of <https://github.com/ultralytics/assets>
- **License of the original:** AGPL-3.0 —
  <https://github.com/ultralytics/ultralytics/blob/main/LICENSE>

## How these files were made

The three files are a format conversion of the original, unmodified weights
`yolov8m.pt`: no retraining, fine-tuning or pruning. They were exported with
the Ultralytics package, version 8.4.43 (PyTorch 2.11.0), on 29 April 2026,
once per input size:

```
yolo export model=yolov8m.pt format=onnx imgsz=320 opset=12
yolo export model=yolov8m.pt format=onnx imgsz=480 opset=12
yolo export model=yolov8m.pt format=onnx imgsz=640 opset=19
```

Each output `yolov8m.onnx` was then renamed to `yolov8m_<size>.onnx`. The
other settings were the same for all three: static shape, batch 1, full
precision, simplified graph, no built-in NMS. These details are also written
by the exporter in the metadata of each file, together with the author
(Ultralytics) and the license (AGPL-3.0). Anyone can reproduce the files with
the commands above; the "source" of an ONNX file, in the sense of the AGPL, is
the original weights file together with the Ultralytics code that exports it,
both available at the addresses above.

## What the license asks of you

You may use, copy and redistribute these files, also together with
MoveSpotter, as long as you:

1. keep this notice and the `LICENSE` file with them;
2. keep the attribution to Ultralytics;
3. distribute them, and any model derived from them, under the AGPL-3.0;
4. if you modify them, or run a modified version as a service that other
   people use over a network, offer those users the corresponding source
   (AGPL-3.0, section 13).

To use the models in a product whose code is not released under a compatible
open-source license, Ultralytics sells a separate Enterprise License:
<https://www.ultralytics.com/license>.

## Relation to MoveSpotter

MoveSpotter is released under the GNU GPL version 3 with additional terms
(see `LICENSE` and `NOTICE` in the program folder). It reads these files at
run time as data; it contains no Ultralytics code and does not need the
Ultralytics package or PyTorch. Section 13 of the GPL version 3 allows the
program and the AGPL-licensed models to be conveyed together, each part
under its own license. MoveSpotter works with any ONNX model that has the
same output layout, so the models can be replaced.

This notice describes how the files are licensed; it is not legal advice.
