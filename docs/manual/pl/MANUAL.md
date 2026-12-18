# MoveSpotter — Instrukcja obsługi

MoveSpotter wyszukuje w nagraniu wideo, na pulpicie lub w strumieniu z kamery **poruszające się obiekty, które pasują do wybranych filtrów**: rodzaj obiektu, kolor, kierunek, prędkość i strefa kadru. Dla każdego znalezionego obiektu zapisuje krótki fragment wideo, z kilkoma sekundami przed i po, a na koniec tworzy raport tekstowy.

Ta instrukcja opisuje wersję skompilowaną, `MoveSpotter.exe`. Pomarańczowe numery na obrazach odpowiadają listom numerowanym w tekście.

## Spis treści

- [1. Zanim zaczniesz](#1-zanim-zaczniesz)
- [2. Okno główne](#2-okno-główne)
- [3. Wybór źródła](#3-wybór-źródła)
- [4. Wyznaczanie obszaru pulpitu](#4-wyznaczanie-obszaru-pulpitu)
- [5. Parametry wspólne](#5-parametry-wspólne)
- [6. Filtry](#6-filtry)
- [7. Uruchamianie analizy](#7-uruchamianie-analizy)
- [8. Wyniki](#8-wyniki)
- [9. Język i instrukcja](#9-język-i-instrukcja)
- [10. Skróty klawiszowe](#10-skróty-klawiszowe)
- [11. Częste problemy](#11-częste-problemy)
- [12. Licencje i autorzy](#12-licencje-i-autorzy)

---

## 1. Zanim zaczniesz

Potrzebny jest komputer z 64-bitowym systemem Windows 10 lub 11. MoveSpotter nie wymaga instalacji: to jeden plik, `MoveSpotter.exe`, który trzyma się w folderze razem z folderem `models`.

```
MoveSpotter\
    MoveSpotter.exe
    models\
        yolov8m_320.onnx
        yolov8m_480.onnx
        yolov8m_640.onnx
```

- **Folder `models` musi znajdować się obok pliku exe.** Zawiera trzy modele rozpoznające obiekty. Jeśli go brakuje, przy uruchamianiu analizy pojawia się błąd **Brak modelu**.
- **Karta graficzna.** Program korzysta z karty graficznej dowolnej marki (NVIDIA, AMD, Intel, także zintegrowanej) przez DirectX 12. Bez odpowiedniej karty używa procesora: działa tak samo, tylko wolniej.
- **Ustawienia.** Wybory dokonane w oknie są zapisywane w pliku `config.json` obok pliku exe i przywracane przy następnym uruchomieniu.
- **Żadne dane nie opuszczają komputera.** Cała analiza odbywa się na twoim komputerze.

**Przy pierwszym uruchomieniu** program pyta o dwie rzeczy, zanim się otworzy.

![Wybór języka](00-language.png)

1. **Język.** Naciśnij ten, który wolisz: można go później zmienić w oknie głównym.

![Warunki użytkowania](00-terms.png)

2. **Warunki użytkowania** w wybranym języku: opisują dozwolone użycie i wyjaśniają, że program jest dostarczany „taki, jaki jest”, bez gwarancji i bez odpowiedzialności autora. Przewiń tekst do końca.
3. **Odrzucam** zamyka program.
4. **Akceptuję** staje się aktywny dopiero po przewinięciu tekstu do końca: naciśnij go, aby otworzyć program.

Wybór zostaje zapamiętany: przy kolejnych uruchomieniach program otwiera się od razu. Warunki są pokazywane ponownie tylko wtedy, gdy zmienią się w nowej wersji. Pełny tekst znajduje się także w pliku `TERMS.md`.

## 2. Okno główne

![Okno główne](01-main.png)

1. **Karty źródeł.** Wybierz, skąd pochodzi obraz: Plik wideo, Pulpit (na żywo), Pulpit (obszar) lub Strumień RTSP.
2. **Ustawienia źródła.** Zmieniają się zależnie od wybranej karty. Zobacz [Wybór źródła](#3-wybór-źródła).
3. **Parametry wspólne.** Folder wyjściowy, długość fragmentów, model i dokładność: dotyczą wszystkich źródeł. Zobacz [Parametry wspólne](#5-parametry-wspólne).
4. **Filtry.** Opisują szukany obiekt. Zobacz [Filtry](#6-filtry).
5. **Start** i **Stop** uruchamiają i zatrzymują analizę.
6. **Wideo.** Podczas analizy odtwarzany jest tu obraz, z czerwonym celownikiem na znalezionych obiektach.
7. **Wiersz stanu.** Postęp, liczniki i przyciski otwierające wyniki.
8. **Instrukcja** otwiera tę instrukcję. Menu obok zmienia **język** programu.

Niżej, w stopce okna, widać ostatni komunikat, używany model i skróty klawiszowe.

## 3. Wybór źródła

![Cztery źródła](02-sources.png)

1. **Plik wideo.** Wpisz ścieżkę do pliku wideo albo wybierz go przyciskiem po prawej stronie pola. Obsługiwane są najpopularniejsze formaty: MP4, AVI, MOV, MKV, WEBM. Nagranie jest analizowane od początku do końca, szybciej niż trwa w rzeczywistości, jeśli komputer na to pozwala.
2. **Pulpit (na żywo).** Program obserwuje na żywo cały monitor. W polu **Monitor** wybierasz który: `0` oznacza wszystkie monitory razem. **Klatki na sekundę** określa, ile obrazów na sekundę przechwytywać: 15 wystarcza prawie zawsze.
3. **Pulpit (obszar).** Jak poprzednie, ale obserwowany jest tylko prostokąt ekranu, na przykład okno odtwarzacza wideo lub programu do monitoringu. Prostokąt wyznacza się przyciskiem **Konfiguruj**: zobacz [Wyznaczanie obszaru pulpitu](#4-wyznaczanie-obszaru-pulpitu).
4. **Strumień RTSP.** Program łączy się z kamerą IP lub sieciowym rejestratorem wideo. Wypełnij:
   - **Login** i **Hasło**: dane logowania do kamery. Zostaw puste, jeśli nie są potrzebne.
   - **Host**: adres kamery, na przykład `192.168.1.64`.
   - **Port**: zwykle `554`.
   - **Ścieżka strumienia**: ścieżka strumienia, która zależy od producenta. Znajdziesz ją w instrukcji kamery. Przykład: `Streaming/Channels/101`.

Jeśli masz już pełny adres, na przykład `rtsp://192.168.1.64:554/Streaming/Channels/101`, możesz wkleić go bez zmian w polu **Host**: port i ścieżka strumienia zostaną z niego odczytane.

Hasło jest zapisywane w postaci zaszyfrowanej przez ochronę danych systemu Windows: może je odczytać tylko twój użytkownik na tym komputerze. Nigdy nie pojawia się w dzienniku ani w raporcie.

Jeśli połączenie zostanie zerwane, program sam ponawia próbę do pięciu razy. Jeśli to się nie uda, kończy analizę i mimo to zapisuje raport.

## 4. Wyznaczanie obszaru pulpitu

Na karcie **Pulpit (obszar)** naciśnij **Konfiguruj**. Okno MoveSpotter znika, a cały ekran przykrywa ciemna zasłona.

![Wyznaczanie obszaru](03-area.png)

1. **Napis u góry** przypomina, co zrobić. Znika, gdy tylko zaczniesz przeciągać.
2. **Prostokąt.** Przytrzymaj lewy przycisk myszy w jednym rogu obszaru i przeciągnij do przeciwległego rogu.
3. **Rozmiar** wyznaczanego obszaru w pikselach.
4. **Linie pomocnicze** podążają za wskaźnikiem i ułatwiają wyrównanie. Gdy puścisz przycisk, obszar jest wybrany, a okno MoveSpotter wraca.

Aby anulować, naciśnij **Esc** lub prawy przycisk myszy. Zbyt mały prostokąt jest pomijany: wystarczy wyznaczyć go ponownie.

Wybrany obszar pojawia się w polu **Obszar przechwytywania** i pozostaje zapisany. Aby go zmienić, naciśnij ponownie **Konfiguruj**: poprzedni obszar pozostaje narysowany jako punkt odniesienia.

## 5. Parametry wspólne

Znajdują się pod kartami i dotyczą każdego źródła.

| Pole | Do czego służy |
| --- | --- |
| **Folder wyjściowy** | Gdzie zapisywane są fragmenty i raport. |
| **Sek. przed** | Ile sekund nagrania zachować przed chwilą, w której obiekt został znaleziony. |
| **Sek. po** | Ile sekund zachować po tym, jak obiekt przestaje być widoczny. |
| **Model** | Model rozpoznający obiekty. **640 (najdokładniejszy)** lepiej widzi obiekty małe i odległe; **320 (najszybszy)** jest najszybszy; **480 (zrównoważony)** to rozwiązanie pośrednie. |
| **Wykonanie** | **Auto** używa karty graficznej, jeśli jest dostępna, w przeciwnym razie procesora. Opcje **CPU** i **GPU (DirectML)** pozwalają wybrać samodzielnie. |
| **Preset** | Ustawia jednocześnie dwa kolejne pola. **Szybki**: co trzecia klatka, wysoki próg. **Zrównoważony**: wszystkie klatki, średni próg. **Dokładny**: niski próg, znajduje więcej, ale może częściej się mylić. **Własny**: odblokowuje oba suwaki. |
| **Analizowane klatki** | Ile klatek sprawdzać: wszystkie albo co drugą, trzecią, czwartą lub piątą. Pomijanie klatek przyspiesza analizę. |
| **Minimalna pewność** | Jak pewny musi być program, zanim uwzględni obiekt. Niska wartość znajduje więcej, wysoka rzadziej się myli. |

## 6. Filtry

Filtry opisują obiekt, który cię interesuje. Obiekt jest zgłaszany tylko wtedy, gdy spełnia **wszystkie** ustawione filtry. Filtr pozostawiony na wartości **dowolny** nie jest stosowany.

| Filtr | Możliwości |
| --- | --- |
| **Obiekt** | osoba, samochód, motocykl, rower, ciężarówka / furgon, autobus, pies, kot. |
| **Kolor** | biały, czarny, czerwony, niebieski, zielony, żółty, pomarańczowy, szary, srebrny. |
| **Kierunek** | lewo → prawo, prawo → lewo, góra → dół, dół → góra. |
| **Szybkość** | wolno, z umiarkowaną szybkością, szybko. |
| **Strefa** | lewa, środek, prawa: jedna trzecia kadru, w której znajduje się obiekt. |

Przycisk z **×** po prawej stronie filtrów przywraca we wszystkich wartość **dowolny**.

Kilka rzeczy, o których warto wiedzieć:

- **Kolor** to dominujący kolor obiektu, mierzony na kilku klatkach. Przy słabym świetle, odblaskach lub pod światło może być niedokładny: jeśli obiekt nie zostaje znaleziony, spróbuj usunąć filtr koloru.
- **Prędkość** jest szacowana na podstawie tego, jak bardzo obiekt przesuwa się w obrazie, a nie w kilometrach na godzinę: zależy więc od odległości i kadru.
- Obiekt jest oceniany dopiero wtedy, gdy **w całości znajdzie się w kadrze**. Dopóki wjeżdża jeszcze od krawędzi, program czeka, ponieważ furgonetka widoczna w połowie może wyglądać jak samochód osobowy.

## 7. Uruchamianie analizy

Naciśnij **Start** lub klawisz **F5**. Po kilku sekundach, potrzebnych na wczytanie modelu, obraz zaczyna być odtwarzany.

![Analiza w toku](04-analysis.png)

1. **Czerwony celownik** oznacza każdy obiekt spełniający filtry i podąża za nim podczas ruchu.
2. **Powiadomienie** pojawia się na chwilę przy każdym nowo znalezionym obiekcie, razem z sygnałem dźwiękowym.
3. **Czas** w nagraniu: pozycja w pliku albo czas, który upłynął od uruchomienia, jeśli źródło jest na żywo.
4. **Postęp.** Przy źródłach na żywo pasek przesuwa się w sposób ciągły, a obok pojawia się `LIVE`.
5. **Liczniki**: pozycja, przeanalizowane klatki, prędkość analizy, znalezione obiekty i zapisane fragmenty.
6. **Stop** (lub klawisz **Esc**) zatrzymuje analizę. Zapisane już fragmenty pozostają, a raport i tak zostaje utworzony.

W przypadku pliku analiza kończy się sama na końcu nagrania. Przy pulpicie i strumieniu trwa do chwili naciśnięcia **Stop**.

Podczas analizy nie można zmieniać źródła ani języka. Jeśli zamkniesz okno w trakcie analizy, program ją zatrzyma, zapisze raport, a potem się zamknie.

## 8. Wyniki

![Wyniki](05-results.png)

1. **Trafienia**: lista znalezionych obiektów z czasem, rodzajem, kolorem, prędkością i strefą.
2. **Dziennik**: co zrobił program, wraz z ewentualnymi błędami.
3. **Folder** otwiera folder z fragmentami.
4. **Raport** otwiera raport tekstowy.
5. **Szczegóły** (lub klawisz **F6**) pokazuje i ukrywa panel z listą i dziennikiem. Jeśli analiza się nie powiedzie, panel otwiera się sam.

W folderze wyjściowym znajdziesz:

| Plik | Zawartość |
| --- | --- |
| `nazwa_match_001.mp4`, `nazwa_match_002.mp4`… | Jeden fragment dla każdego przejazdu, z celownikiem narysowanym na obiektach. Jeśli dwa obiekty przejeżdżają w krótkim odstępie czasu, trafiają do tego samego fragmentu. |
| `nazwa_match_report.txt` | Raport: źródło, model, użyte filtry i lista znalezionych obiektów wraz z czasem. |

`nazwa` to nazwa analizowanego nagrania. Dla źródeł na żywo jest to `desktop_`, `area_` lub `rtsp_` z dodaną datą i godziną uruchomienia, dzięki czemu każda analiza ma własne pliki.

## 9. Język i instrukcja

Menu w prawym górnym rogu, obok przycisku **Instrukcja**, zmienia język: italiano, English, Deutsch, Français, Español, Nederlands, Polski, Ελληνικά i Shqip. Język wybiera się przy pierwszym uruchomieniu i można go tu zmienić w dowolnej chwili. Raport i dziennik są zapisywane w wybranym języku.

**Instrukcja** (lub klawisz **F1**) otwiera tę instrukcję w języku programu. W oknie instrukcji spis treści po lewej prowadzi do rozdziałów, **Ctrl+F** przeszukuje tekst, a kliknięcie obrazu otwiera go w pełnym rozmiarze.

## 10. Skróty klawiszowe

| Klawisz | Działanie |
| --- | --- |
| **F1** | Otwiera instrukcję. |
| **F5** | Uruchamia analizę. |
| **Esc** | Zatrzymuje analizę. |
| **F6** | Pokazuje lub ukrywa Szczegóły. |

## 11. Częste problemy

**Pojawia się „Brak modelu”.** Folder `models` nie znajduje się obok `MoveSpotter.exe` albo brakuje jednego z trzech plików. Umieść go z powrotem na miejscu.

**Analiza jest wolna.** Wybierz mniejszy model, preset **Szybki** albo zwiększ krok w polu **Analizowane klatki**. Po uruchomieniu sprawdź w stopce okna, czy analiza działa na `Dml` (karta graficzna), czy na `CPU` (procesor).

**Obiekt nie zostaje znaleziony.** Usuwaj po jednym filtrze, zaczynając od koloru, aby sprawdzić, który go wyklucza. Wypróbuj preset **Dokładny** i model **640 (najdokładniejszy)**. Obiekty bardzo małe, odległe lub częściowo zasłonięte mogą zostać pominięte.

**Zgłaszane są obiekty niezwiązane z szukanym.** Zwiększ wartość **Minimalna pewność** albo dodaj filtr.

**Strumień RTSP się nie otwiera.** Sprawdź adres, port, ścieżkę strumienia i dane logowania. Upewnij się, że kamera jest osiągalna z sieci komputera i że ten sam adres otwiera się w odtwarzaczu takim jak VLC.

**Przy pulpicie nic nie zostaje znalezione.** Sprawdź, czy wybrano właściwy monitor lub obszar: w panelu wideo musi być widoczne to, co chcesz analizować.

**Fragmenty na żywo są odtwarzane za szybko lub za wolno.** Dzieje się tak, gdy komputer nie nadąża z analizą wszystkich żądanych klatek. Zmniejsz wartość **Klatki na sekundę** albo wybierz mniejszy model.

## 12. Licencje i autorzy

MoveSpotter jest wolnym oprogramowaniem, rozpowszechnianym na licencji GNU GPL w wersji 3 z dodatkowymi warunkami: informacja o autorze musi zostać zachowana, a zmodyfikowane wersje muszą używać innej nazwy i innego logo. Modele w folderze `models` to YOLOv8m firmy Ultralytics i mają inną licencję, GNU AGPL w wersji 3. Szczegóły znajdują się w plikach `LICENSE`, `NOTICE`, `THIRD_PARTY_LICENSES.md` i `models/NOTICE.md` dołączonych do programu.

Autor: Andrea Cumini — andrea@osintinfo.net — <https://www.osintinfo.net>
