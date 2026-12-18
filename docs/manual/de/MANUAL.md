# MoveSpotter — Benutzerhandbuch

MoveSpotter sucht in einem Video, auf dem Desktop oder im Stream einer Kamera nach **bewegten Objekten, die zu den gewählten Filtern passen**: Art des Objekts, Farbe, Richtung, Geschwindigkeit und Bereich des Bildes. Von jedem gefundenen Objekt speichert es einen kurzen Videoausschnitt, mit einigen Sekunden davor und danach, und schreibt am Ende einen Textbericht.

Dieses Handbuch beschreibt die kompilierte Version, `MoveSpotter.exe`. Die orangefarbenen Zahlen in den Bildern entsprechen den nummerierten Listen im Text.

## Inhalt

- [1. Bevor es losgeht](#1-bevor-es-losgeht)
- [2. Das Hauptfenster](#2-das-hauptfenster)
- [3. Die Quelle wählen](#3-die-quelle-wählen)
- [4. Den Desktop-Bereich aufziehen](#4-den-desktop-bereich-aufziehen)
- [5. Gemeinsame Parameter](#5-gemeinsame-parameter)
- [6. Filter](#6-filter)
- [7. Die Analyse starten](#7-die-analyse-starten)
- [8. Die Ergebnisse](#8-die-ergebnisse)
- [9. Sprache und Handbuch](#9-sprache-und-handbuch)
- [10. Tastenkürzel](#10-tastenkürzel)
- [11. Häufige Probleme](#11-häufige-probleme)
- [12. Lizenzen und Danksagung](#12-lizenzen-und-danksagung)

---

## 1. Bevor es losgeht

Benötigt wird ein PC mit Windows 10 oder 11 in 64 Bit. MoveSpotter wird nicht installiert: Es ist eine einzige Datei, `MoveSpotter.exe`, die zusammen mit dem Ordner `models` in einem Ordner liegt.

```
MoveSpotter\
    MoveSpotter.exe
    models\
        yolov8m_320.onnx
        yolov8m_480.onnx
        yolov8m_640.onnx
```

- **Der Ordner `models` muss neben der exe liegen.** Er enthält die drei Modelle, die die Objekte erkennen. Fehlt er, erscheint beim Start der Analyse der Fehler **Modell fehlt**.
- **Grafikkarte.** Das Programm nutzt die Grafikkarte jedes Herstellers (NVIDIA, AMD, Intel, auch integrierte) über DirectX 12. Ohne geeignete Karte nutzt es den Prozessor: Es funktioniert trotzdem, nur langsamer.
- **Einstellungen.** Die im Fenster getroffene Auswahl wird in der Datei `config.json` neben der exe gespeichert und beim nächsten Öffnen wiederhergestellt.
- **Keine Daten verlassen den PC.** Die gesamte Analyse läuft auf deinem Computer.

**Beim ersten Start** fragt das Programm zwei Dinge ab, bevor es sich öffnet.

![Auswahl der Sprache](00-language.png)

1. **Die Sprache.** Drücke die gewünschte: Du kannst sie später im Hauptfenster ändern.

![Nutzungsbedingungen](00-terms.png)

2. **Die Nutzungsbedingungen** in der gewählten Sprache: Sie beschreiben die zulässige Nutzung und erklären, dass das Programm „wie es ist“ bereitgestellt wird, ohne Gewährleistung und ohne Haftung des Autors. Scrolle den Text bis zum Ende.
3. **Ich lehne ab** beendet das Programm.
4. **Ich akzeptiere** wird erst aktiv, nachdem der Text bis zum Ende gescrollt wurde: Drücke darauf, um das Programm zu öffnen.

Die Auswahl wird gespeichert: Bei den nächsten Starts öffnet sich das Programm direkt. Die Bedingungen werden nur dann erneut angezeigt, wenn sie sich mit einer neuen Version ändern. Der vollständige Text steht auch in der Datei `TERMS.md`.

## 2. Das Hauptfenster

![Das Hauptfenster](01-main.png)

1. **Reiter der Quellen.** Wähle, woher das Video kommt: Videodatei, Desktop (live), Desktop (Bereich) oder RTSP-Stream.
2. **Einstellungen der Quelle.** Sie ändern sich je nach gewähltem Reiter. Siehe [Die Quelle wählen](#3-die-quelle-wählen).
3. **Gemeinsame Parameter.** Ausgabeordner, Länge der Ausschnitte, Modell und Genauigkeit: Sie gelten für alle Quellen. Siehe [Gemeinsame Parameter](#5-gemeinsame-parameter).
4. **Filter.** Sie beschreiben das gesuchte Objekt. Siehe [Filter](#6-filter).
5. **Start** und **Stopp** starten und stoppen die Analyse.
6. **Video.** Während der Analyse läuft hier das Video, mit einem roten Fadenkreuz auf den gefundenen Objekten.
7. **Statuszeile.** Fortschritt, Zähler und die Schaltflächen zum Öffnen der Ergebnisse.
8. **Handbuch** öffnet dieses Handbuch. Das Menü daneben ändert die **Sprache** des Programms.

Darunter, in der Fußzeile des Fensters, stehen die letzte Meldung, das verwendete Modell und die Tastenkürzel.

## 3. Die Quelle wählen

![Die vier Quellen](02-sources.png)

1. **Videodatei.** Gib den Pfad des Videos ein oder wähle es mit der Schaltfläche rechts neben dem Feld. Die gängigsten Formate werden akzeptiert: MP4, AVI, MOV, MKV, WEBM. Das Video wird von Anfang bis Ende analysiert, schneller als seine tatsächliche Dauer, wenn der Computer es schafft.
2. **Desktop (live).** Das Programm beobachtet live einen ganzen Monitor. Unter **Monitor** wählst du, welchen: `0` bedeutet alle Monitore zusammen. **Bilder pro Sekunde** legt fest, wie viele Bilder pro Sekunde aufgenommen werden: 15 passen fast immer.
3. **Desktop (Bereich).** Wie die vorige Quelle, aber es wird nur ein Rechteck des Bildschirms beobachtet, zum Beispiel das Fenster eines Videoplayers oder eines Programms zur Videoüberwachung. Das Rechteck wird mit **Einrichten** aufgezogen: siehe [Den Desktop-Bereich aufziehen](#4-den-desktop-bereich-aufziehen).
4. **RTSP-Stream.** Das Programm verbindet sich mit einer IP-Kamera oder einem Netzwerk-Videorekorder. Fülle aus:
   - **Benutzer** und **Passwort**: die Zugangsdaten der Kamera. Leer lassen, wenn sie nicht nötig sind.
   - **Host**: die Adresse der Kamera, zum Beispiel `192.168.1.64`.
   - **Port**: meist `554`.
   - **Stream-Pfad**: der Pfad des Streams, der vom Hersteller abhängt. Er steht im Handbuch der Kamera. Beispiel: `Streaming/Channels/101`.

Wenn du die vollständige Adresse schon hast, etwa `rtsp://192.168.1.64:554/Streaming/Channels/101`, kannst du sie unverändert in das Feld **Host** einfügen: Port und Stream-Pfad werden daraus übernommen.

Das Passwort wird mit dem Windows-Datenschutz verschlüsselt gespeichert: Nur dein Benutzer auf diesem PC kann es lesen. Es erscheint nie im Protokoll oder im Bericht.

Bricht die Verbindung ab, versucht es das Programm von selbst bis zu fünfmal erneut. Gelingt es nicht, beendet es die Analyse und schreibt trotzdem den Bericht.

## 4. Den Desktop-Bereich aufziehen

Drücke im Reiter **Desktop (Bereich)** auf **Einrichten**. Das Fenster von MoveSpotter wird ausgeblendet und ein dunkler Schleier legt sich über den ganzen Bildschirm.

![Den Bereich aufziehen](03-area.png)

1. **Der Text oben** erinnert daran, was zu tun ist. Er verschwindet, sobald du zu ziehen beginnst.
2. **Das Rechteck.** Halte die linke Maustaste an einer Ecke des Bereichs gedrückt und ziehe bis zur gegenüberliegenden Ecke.
3. **Die Größe** des aufgezogenen Bereichs in Pixeln.
4. **Die Hilfslinien** folgen dem Mauszeiger und helfen beim Ausrichten. Wenn du die Taste loslässt, ist der Bereich gewählt und das Fenster von MoveSpotter kehrt zurück.

Zum Abbrechen drücke **Esc** oder die rechte Maustaste. Ein zu kleines Rechteck wird ignoriert: Ziehe es einfach noch einmal auf.

Der gewählte Bereich erscheint im Feld **Aufnahmebereich** und bleibt gespeichert. Um ihn zu ändern, drücke erneut auf **Einrichten**: Der bisherige Bereich bleibt als Orientierung eingezeichnet.

## 5. Gemeinsame Parameter

Sie stehen unter den Reitern und gelten für jede Quelle.

| Feld | Wozu es dient |
| --- | --- |
| **Ausgabeordner** | Wo die Ausschnitte und der Bericht gespeichert werden. |
| **Sek. davor** | Wie viele Sekunden Video vor dem Moment behalten werden, in dem das Objekt gefunden wird. |
| **Sek. danach** | Wie viele Sekunden behalten werden, nachdem das Objekt nicht mehr zu sehen ist. |
| **Modell** | Das Modell, das die Objekte erkennt. **640 (am genauesten)** sieht kleine und entfernte Objekte besser; **320 (am schnellsten)** ist das schnellste; **480 (ausgewogen)** liegt dazwischen. |
| **Ausführung** | **Auto** nutzt die Grafikkarte, wenn es eine gibt, sonst den Prozessor. Mit **CPU** oder **GPU (DirectML)** wählst du selbst. |
| **Preset** | Stellt die beiden folgenden Felder gemeinsam ein. **Schnell**: jedes dritte Bild, hohe Schwelle. **Ausgewogen**: alle Bilder, mittlere Schwelle. **Genau**: niedrige Schwelle, findet mehr, kann sich aber öfter irren. **Benutzerdefiniert**: gibt die beiden Regler frei. |
| **Analysierte Bilder** | Wie viele Bilder betrachtet werden: alle oder jedes zweite, dritte, vierte oder fünfte. Bilder zu überspringen macht die Analyse schneller. |
| **Mindestkonfidenz** | Wie sicher das Programm sein muss, bevor es ein Objekt berücksichtigt. Ein niedriger Wert findet mehr, ein hoher irrt sich seltener. |

## 6. Filter

Die Filter beschreiben das Objekt, das dich interessiert. Ein Objekt wird nur gemeldet, wenn es **alle** eingestellten Filter erfüllt. Ein Filter, der auf **beliebig** steht, wird nicht angewendet.

| Filter | Auswahl |
| --- | --- |
| **Objekt** | Person, Auto, Motorrad, Fahrrad, Lkw / Transporter, Bus, Hund, Katze. |
| **Farbe** | weiß, schwarz, rot, blau, grün, gelb, orange, grau, silber. |
| **Richtung** | links → rechts, rechts → links, oben → unten, unten → oben. |
| **Geschwindigkeit** | langsam, mit mittlerer Geschwindigkeit, schnell. |
| **Zone** | links, Mitte, rechts: das Drittel des Bildes, in dem sich das Objekt befindet. |

Die Schaltfläche mit dem **×** rechts neben den Filtern setzt alle auf **beliebig** zurück.

Einige Dinge, die man wissen sollte:

- Die **Farbe** ist die vorherrschende Farbe des Objekts, über mehrere Bilder gemessen. Bei wenig Licht, Spiegelungen oder Gegenlicht kann sie ungenau sein: Wird ein Objekt nicht gefunden, versuche es ohne den Farbfilter.
- Die **Geschwindigkeit** wird danach geschätzt, wie weit sich das Objekt im Bild bewegt, nicht in Kilometern pro Stunde: Sie hängt also von der Entfernung und vom Bildausschnitt ab.
- Ein Objekt wird erst bewertet, wenn es **vollständig im Bild ist**. Solange es noch vom Rand hereinkommt, wartet das Programm, denn ein halb sichtbarer Transporter kann wie ein Auto aussehen.

## 7. Die Analyse starten

Drücke **Start** oder die Taste **F5**. Nach einigen Sekunden, der Zeit zum Laden des Modells, beginnt das Video zu laufen.

![Laufende Analyse](04-analysis.png)

1. **Das rote Fadenkreuz** markiert jedes Objekt, das die Filter erfüllt, und folgt ihm bei der Bewegung.
2. **Der Hinweis** erscheint kurz bei jedem neu gefundenen Objekt, zusammen mit einem Signalton.
3. **Die Zeit** im Video: die Position in der Datei oder, bei einer Live-Quelle, die seit dem Start vergangene Zeit.
4. **Der Fortschritt.** Bei Live-Quellen läuft der Balken fortlaufend und daneben steht `LIVE`.
5. **Die Zähler**: Position, analysierte Bilder, Geschwindigkeit der Analyse, gefundene Objekte und gespeicherte Ausschnitte.
6. **Stopp** (oder die Taste **Esc**) stoppt die Analyse. Die bereits gespeicherten Ausschnitte bleiben erhalten und der Bericht wird trotzdem geschrieben.

Bei einer Datei endet die Analyse von selbst am Ende des Videos. Beim Desktop und beim Stream läuft sie weiter, bis du **Stopp** drückst.

Während der Analyse lassen sich Quelle und Sprache nicht ändern. Schließt du das Fenster bei laufender Analyse, stoppt das Programm sie, schreibt den Bericht und beendet sich dann.

## 8. Die Ergebnisse

![Die Ergebnisse](05-results.png)

1. **Treffer**: die Liste der gefundenen Objekte mit Zeit, Art, Farbe, Geschwindigkeit und Bereich.
2. **Protokoll**: was das Programm getan hat, mit eventuellen Fehlern.
3. **Ordner** öffnet den Ordner mit den Ausschnitten.
4. **Bericht** öffnet den Textbericht.
5. **Details** (oder die Taste **F6**) blendet das Feld mit der Liste und dem Protokoll ein und aus. Schlägt die Analyse fehl, öffnet es sich von selbst.

Im Ausgabeordner findest du:

| Datei | Inhalt |
| --- | --- |
| `name_match_001.mp4`, `name_match_002.mp4`… | Ein Ausschnitt für jede Durchfahrt, mit dem Fadenkreuz auf den Objekten. Kommen zwei Objekte kurz nacheinander vorbei, landen sie im selben Ausschnitt. |
| `name_match_report.txt` | Der Bericht: Quelle, Modell, verwendete Filter und die Liste der gefundenen Objekte mit der Zeit. |

`name` ist der Name des analysierten Videos. Bei Live-Quellen ist es `desktop_`, `area_` oder `rtsp_`, gefolgt von Datum und Uhrzeit des Starts, sodass jede Analyse ihre eigenen Dateien hat.

## 9. Sprache und Handbuch

Das Menü oben rechts, neben **Handbuch**, ändert die Sprache: italiano, English, Deutsch, Français, Español, Nederlands, Polski, Ελληνικά und Shqip. Die Sprache wird beim ersten Start gewählt und lässt sich hier jederzeit ändern. Bericht und Protokoll werden in der gewählten Sprache geschrieben.

**Handbuch** (oder die Taste **F1**) öffnet dieses Handbuch in der Sprache des Programms. Im Handbuchfenster führt das Inhaltsverzeichnis links zu den Kapiteln, **Strg+F** sucht im Text und ein Klick auf ein Bild öffnet es in voller Größe.

## 10. Tastenkürzel

| Taste | Aktion |
| --- | --- |
| **F1** | Öffnet das Handbuch. |
| **F5** | Startet die Analyse. |
| **Esc** | Stoppt die Analyse. |
| **F6** | Blendet Details ein oder aus. |

## 11. Häufige Probleme

**Es erscheint „Modell fehlt“.** Der Ordner `models` liegt nicht neben `MoveSpotter.exe` oder eine der drei Dateien fehlt. Lege ihn wieder an seinen Platz.

**Die Analyse ist langsam.** Wähle ein kleineres Modell, das Preset **Schnell** oder erhöhe den Schritt unter **Analysierte Bilder**. Prüfe nach dem Start in der Fußzeile des Fensters, ob die Ausführung auf `Dml` (Grafikkarte) oder `CPU` (Prozessor) läuft.

**Ein Objekt wird nicht gefunden.** Entferne einen Filter nach dem anderen, beginnend mit der Farbe, um herauszufinden, welcher es ausschließt. Versuche das Preset **Genau** und das Modell **640 (am genauesten)**. Sehr kleine, weit entfernte oder teilweise verdeckte Objekte können übersehen werden.

**Es werden Objekte gemeldet, die nicht dazugehören.** Erhöhe die **Mindestkonfidenz** oder füge einen Filter hinzu.

**Der RTSP-Stream lässt sich nicht öffnen.** Prüfe Adresse, Port, Stream-Pfad und Zugangsdaten. Stelle sicher, dass die Kamera aus dem Netzwerk des PCs erreichbar ist und dass sich dieselbe Adresse in einem Player wie VLC öffnen lässt.

**Mit dem Desktop wird nichts gefunden.** Prüfe, ob du den richtigen Monitor oder Bereich gewählt hast: Im Videofeld muss das erscheinen, was du analysieren willst.

**Live-Ausschnitte laufen zu schnell oder zu langsam.** Das passiert, wenn der Computer nicht alle angeforderten Bilder analysieren kann. Verringere **Bilder pro Sekunde** oder wähle ein kleineres Modell.

## 12. Lizenzen und Danksagung

MoveSpotter ist freie Software unter der GNU GPL Version 3 mit zusätzlichen Bedingungen: Die Nennung des Autors muss erhalten bleiben und geänderte Versionen müssen einen anderen Namen und ein anderes Logo verwenden. Die Modelle im Ordner `models` sind YOLOv8m von Ultralytics und haben eine andere Lizenz, die GNU AGPL Version 3. Die Einzelheiten stehen in den Dateien `LICENSE`, `NOTICE`, `THIRD_PARTY_LICENSES.md` und `models/NOTICE.md`, die mit dem Programm verteilt werden.

Autor: Andrea Cumini — andrea@osintinfo.net — <https://www.osintinfo.net>
