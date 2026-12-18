# MoveSpotter — User manual

MoveSpotter looks in a video, on the desktop or in a camera stream for the **moving objects that match the filters** you choose: type of object, colour, direction, speed and zone of the frame. For every object found it saves a short video clip, with a few seconds before and after, and at the end it writes a text report.

This manual describes the compiled version, `MoveSpotter.exe`. The orange numbers on the pictures match the numbered lists in the text.

## Contents

- [1. Before you start](#1-before-you-start)
- [2. The main window](#2-the-main-window)
- [3. Choosing the source](#3-choosing-the-source)
- [4. Drawing the desktop area](#4-drawing-the-desktop-area)
- [5. Common parameters](#5-common-parameters)
- [6. Filters](#6-filters)
- [7. Starting the analysis](#7-starting-the-analysis)
- [8. The results](#8-the-results)
- [9. Language and manual](#9-language-and-manual)
- [10. Keyboard shortcuts](#10-keyboard-shortcuts)
- [11. Common problems](#11-common-problems)
- [12. Licences and credits](#12-licences-and-credits)

---

## 1. Before you start

You need a PC with 64-bit Windows 10 or 11. MoveSpotter is not installed: it is a single file, `MoveSpotter.exe`, kept in a folder together with the `models` folder.

```
MoveSpotter\
    MoveSpotter.exe
    models\
        yolov8m_320.onnx
        yolov8m_480.onnx
        yolov8m_640.onnx
```

- **The `models` folder must stay next to the exe.** It holds the three models that recognise the objects. If it is missing, the error **Model missing** appears when the analysis starts.
- **Graphics card.** The program uses the graphics card of any brand (NVIDIA, AMD, Intel, integrated ones too) through DirectX 12. Without a suitable card it uses the processor: it still works, only more slowly.
- **Settings.** The choices made in the window are saved in the file `config.json` next to the exe and restored the next time you open the program.
- **No data leaves the PC.** The whole analysis runs on your computer.

**At the first start** the program asks two things before it opens.

![Choosing the language](00-language.png)

1. **The language.** Press the one you prefer: you can change it later from the main window.

![Terms of use](00-terms.png)

2. **The terms of use**, in the chosen language: they describe the permitted use and explain that the program is provided "as is", without warranty and without liability of the author. Scroll the text to the end.
3. **I decline** closes the program.
4. **I accept** becomes active only after the text has been scrolled to the end: press it to open the program.

The choice is remembered: the following times the program opens directly. The terms are shown again only if they change with a new version. The full text is also in the `TERMS.md` file.

## 2. The main window

![The main window](01-main.png)

1. **Source tabs.** Choose where the video comes from: Video file, Desktop (live), Desktop (area) or RTSP stream.
2. **Source settings.** They change with the tab you chose. See [Choosing the source](#3-choosing-the-source).
3. **Common parameters.** Output folder, length of the clips, model and accuracy: they apply to every source. See [Common parameters](#5-common-parameters).
4. **Filters.** They describe the object you are looking for. See [Filters](#6-filters).
5. **Start** and **Stop** start and stop the analysis.
6. **Video.** During the analysis the video plays here, with a red reticle on the objects found.
7. **Status row.** Progress, counters and the buttons that open the results.
8. **Manual** opens this manual. The menu next to it changes the **language** of the program.

Below, the footer of the window shows the last message, the model in use and the keyboard shortcuts.

## 3. Choosing the source

![The four sources](02-sources.png)

1. **Video file.** Type the path of the video or pick it with the button to the right of the field. The most common formats are accepted: MP4, AVI, MOV, MKV, WEBM. The video is analysed from start to end, faster than its real duration if the computer can manage it.
2. **Desktop (live).** The program watches a whole monitor live. In **Monitor** choose which one: `0` means all the monitors together. **Frames per second** sets how many pictures per second to capture: 15 is fine in almost every case.
3. **Desktop (area).** Like the previous one, but it watches only a rectangle of the screen, for example the window of a video player or of a CCTV program. Draw the rectangle with **Configure**: see [Drawing the desktop area](#4-drawing-the-desktop-area).
4. **RTSP stream.** The program connects to an IP camera or a network video recorder. Fill in:
   - **Login** and **Password**: the credentials of the camera. Leave them empty if they are not needed.
   - **Host**: the address of the camera, for example `192.168.1.64`.
   - **Port**: usually `554`.
   - **Stream path**: the path of the stream, which depends on the brand. You find it in the camera's manual. Example: `Streaming/Channels/101`.

If you already have the complete address, such as `rtsp://192.168.1.64:554/Streaming/Channels/101`, you can paste it as it is in the **Host** field: port and stream path are taken from it.

The password is saved encrypted with Windows data protection: only your user on this PC can read it. It never appears in the log or in the report.

If the connection drops, the program tries again by itself up to five times. If it cannot reconnect it closes the analysis and still writes the report.

## 4. Drawing the desktop area

In the **Desktop (area)** tab press **Configure**. The MoveSpotter window hides and a dark veil covers the whole screen.

![Drawing the area](03-area.png)

1. **The text at the top** reminds you what to do. It disappears as soon as you start dragging.
2. **The rectangle.** Hold the left mouse button on one corner of the area and drag to the opposite corner.
3. **The size** in pixels of the area you are drawing.
4. **The guide lines** follow the pointer and help you align. When you release the button the area is chosen and the MoveSpotter window comes back.

To cancel press **Esc** or the right mouse button. A rectangle that is too small is ignored: just draw it again.

The chosen area appears in the **Area to capture** field and stays saved. To change it press **Configure** again: the previous area stays drawn as a reference.

## 5. Common parameters

They are below the tabs and apply to any source.

| Field | What it is for |
| --- | --- |
| **Output folder** | Where the clips and the report are saved. |
| **Sec. before** | How many seconds of video to keep before the moment the object is found. |
| **Sec. after** | How many seconds to keep after the object is no longer visible. |
| **Model** | The model that recognises the objects. **640 (most accurate)** sees small and distant objects better; **320 (fastest)** is the quickest; **480 (balanced)** is in between. |
| **Runs on** | **Auto** uses the graphics card if there is one, otherwise the processor. With **CPU** or **GPU (DirectML)** you choose yourself. |
| **Preset** | Sets the two following fields together. **Fast**: one frame in three, high threshold. **Balanced**: every frame, medium threshold. **Accurate**: low threshold, finds more but can make more mistakes. **Custom**: unlocks the two sliders. |
| **Frames analysed** | How many frames to look at: all of them, or one every two, three, four or five. Skipping some makes the analysis faster. |
| **Minimum confidence** | How sure the program must be before it takes an object into account. A low value finds more, a high one makes fewer mistakes. |

## 6. Filters

The filters describe the object you are interested in. An object is reported only if it meets **all** the filters you set. A filter left on **any** is not applied.

| Filter | Choices |
| --- | --- |
| **Object** | person, car, motorcycle, bicycle, truck / van, bus, dog, cat. |
| **Colour** | white, black, red, blue, green, yellow, orange, grey, silver. |
| **Direction** | left → right, right → left, top → bottom, bottom → top. |
| **Speed** | slowly, at moderate speed, fast. |
| **Zone** | left, centre, right: the third of the frame where the object is. |

The button with the **×** to the right of the filters puts them all back on **any**.

A few things to know:

- The **colour** is the prevailing colour of the object, measured over several frames. In poor light, with reflections or against the light it can be inaccurate: if an object is not found, try removing the colour filter.
- The **speed** is estimated from how far the object moves in the picture, not in kilometres per hour: so it depends on the distance and on the framing.
- An object is evaluated only when it has **entered the frame completely**. While it is still coming in from the edge the program waits, because a van seen by half can look like a car.

## 7. Starting the analysis

Press **Start** or the **F5** key. After a few seconds, the time needed to load the model, the video starts playing.

![Analysis running](04-analysis.png)

1. **The red reticle** marks every object that meets the filters and follows it as it moves.
2. **The notice** appears for a moment at every new object found, together with a beep.
3. **The time** in the video: the position in the file, or the time elapsed since the start if the source is live.
4. **The progress.** With live sources the bar moves continuously and `LIVE` appears next to it.
5. **The counters**: position, frames analysed, analysis speed, objects found and clips saved.
6. **Stop** (or the **Esc** key) stops the analysis. The clips already saved stay and the report is written anyway.

With a file the analysis ends by itself at the end of the video. With the desktop and with the stream it goes on until you press **Stop**.

During the analysis you cannot change the source or the language. If you close the window while the analysis is running, the program stops it, writes the report and then closes.

## 8. The results

![The results](05-results.png)

1. **Matches**: the list of the objects found, with time, type, colour, speed and zone.
2. **Log**: what the program did, with any errors.
3. **Folder** opens the folder with the clips.
4. **Report** opens the text report.
5. **Details** (or the **F6** key) shows and hides the panel with the list and the log. If the analysis fails it opens by itself.

In the output folder you find:

| File | Content |
| --- | --- |
| `name_match_001.mp4`, `name_match_002.mp4`… | One clip for every passage, with the reticle drawn on the objects. If two objects pass a short time apart they end up in the same clip. |
| `name_match_report.txt` | The report: source, model, filters used and the list of the objects found with their time. |

`name` is the name of the video analysed. For live sources it is `desktop_`, `area_` or `rtsp_` followed by the date and time of the start, so every analysis has its own files.

## 9. Language and manual

The menu at the top right, next to **Manual**, changes the language: italiano, English, Deutsch, Français, Español, Nederlands, Polski, Ελληνικά and Shqip. The language is chosen at the first start and can be changed here at any time. The report and the log are written in the chosen language.

**Manual** (or the **F1** key) opens this manual in the language of the program. In the manual window the contents on the left lead to the chapters, **Ctrl+F** searches the text and a click on a picture opens it full size.

## 10. Keyboard shortcuts

| Key | Action |
| --- | --- |
| **F1** | Opens the manual. |
| **F5** | Starts the analysis. |
| **Esc** | Stops the analysis. |
| **F6** | Shows or hides Details. |

## 11. Common problems

**"Model missing" appears.** The `models` folder is not next to `MoveSpotter.exe`, or one of the three files is missing. Put it back in place.

**The analysis is slow.** Choose a smaller model, the **Fast** preset, or increase the step in **Frames analysed**. After the start, check in the footer of the window whether it runs on `Dml` (graphics card) or `CPU` (processor).

**An object is not found.** Remove one filter at a time, starting with the colour, to see which one excludes it. Try the **Accurate** preset and the **640 (most accurate)** model. Objects that are very small, far away or partly hidden can be missed.

**Unrelated objects are reported.** Raise the **Minimum confidence** or add a filter.

**The RTSP stream does not open.** Check address, port, stream path and credentials. Make sure the camera can be reached from the PC's network and that the same address opens in a player such as VLC.

**Nothing is found with the desktop.** Check that you chose the right monitor or area: what you want to analyse must appear in the video panel.

**Live clips play too fast or too slow.** It happens when the computer cannot analyse all the frames requested. Lower **Frames per second** or choose a smaller model.

## 12. Licences and credits

MoveSpotter is free software, released under the GNU GPL version 3 with additional terms: the attribution to the author must be kept and modified versions must use a different name and logo. The models in the `models` folder are YOLOv8m by Ultralytics and have a different licence, the GNU AGPL version 3. The details are in the files `LICENSE`, `NOTICE`, `THIRD_PARTY_LICENSES.md` and `models/NOTICE.md` distributed with the program.

Author: Andrea Cumini — andrea@osintinfo.net — <https://www.osintinfo.net>
