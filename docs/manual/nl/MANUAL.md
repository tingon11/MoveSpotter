# MoveSpotter — Gebruikershandleiding

MoveSpotter zoekt in een video, op het bureaublad of in de stream van een camera naar **bewegende objecten die voldoen aan de filters** die je kiest: soort object, kleur, richting, snelheid en zone van het beeld. Van elk gevonden object bewaart het een kort videofragment, met enkele seconden ervoor en erna, en aan het einde schrijft het een tekstrapport.

Deze handleiding beschrijft de gecompileerde versie, `MoveSpotter.exe`. De oranje cijfers op de afbeeldingen komen overeen met de genummerde lijsten in de tekst.

## Inhoud

- [1. Voordat je begint](#1-voordat-je-begint)
- [2. Het hoofdvenster](#2-het-hoofdvenster)
- [3. De bron kiezen](#3-de-bron-kiezen)
- [4. Het bureaubladgebied tekenen](#4-het-bureaubladgebied-tekenen)
- [5. Gemeenschappelijke parameters](#5-gemeenschappelijke-parameters)
- [6. Filters](#6-filters)
- [7. De analyse starten](#7-de-analyse-starten)
- [8. De resultaten](#8-de-resultaten)
- [9. Taal en handleiding](#9-taal-en-handleiding)
- [10. Sneltoetsen](#10-sneltoetsen)
- [11. Veelvoorkomende problemen](#11-veelvoorkomende-problemen)
- [12. Licenties en credits](#12-licenties-en-credits)

---

## 1. Voordat je begint

Je hebt een pc nodig met 64-bits Windows 10 of 11. MoveSpotter wordt niet geïnstalleerd: het is één bestand, `MoveSpotter.exe`, dat je in een map bewaart samen met de map `models`.

```
MoveSpotter\
    MoveSpotter.exe
    models\
        yolov8m_320.onnx
        yolov8m_480.onnx
        yolov8m_640.onnx
```

- **De map `models` moet naast de exe staan.** Ze bevat de drie modellen die de objecten herkennen. Ontbreekt ze, dan verschijnt bij het starten van de analyse de fout **Model ontbreekt**.
- **Videokaart.** Het programma gebruikt de videokaart van elk merk (NVIDIA, AMD, Intel, ook geïntegreerd) via DirectX 12. Zonder geschikte kaart gebruikt het de processor: het werkt dan ook, maar trager.
- **Instellingen.** De keuzes die je in het venster maakt, worden bewaard in het bestand `config.json` naast de exe en bij de volgende keer openen teruggezet.
- **Er verlaten geen gegevens de pc.** De hele analyse gebeurt op je eigen computer.

**Bij de eerste start** vraagt het programma twee dingen voordat het opent.

![De taal kiezen](00-language.png)

1. **De taal.** Druk op de taal van je voorkeur: je kunt ze later wijzigen in het hoofdvenster.

![Gebruiksvoorwaarden](00-terms.png)

2. **De gebruiksvoorwaarden**, in de gekozen taal: ze beschrijven het toegestane gebruik en leggen uit dat het programma wordt geleverd "zoals het is", zonder garantie en zonder aansprakelijkheid van de auteur. Scrol de tekst tot het einde.
3. **Ik weiger** sluit het programma af.
4. **Ik accepteer** wordt pas actief nadat de tekst tot het einde is gescrold: druk erop om het programma te openen.

De keuze wordt onthouden: de volgende keren opent het programma meteen. De voorwaarden worden alleen opnieuw getoond als ze met een nieuwe versie wijzigen. De volledige tekst staat ook in het bestand `TERMS.md`.

## 2. Het hoofdvenster

![Het hoofdvenster](01-main.png)

1. **Tabbladen van de bronnen.** Kies waar de video vandaan komt: Videobestand, Bureaublad (live), Bureaublad (gebied) of RTSP-stream.
2. **Instellingen van de bron.** Ze veranderen met het gekozen tabblad. Zie [De bron kiezen](#3-de-bron-kiezen).
3. **Gemeenschappelijke parameters.** Uitvoermap, lengte van de fragmenten, model en nauwkeurigheid: ze gelden voor alle bronnen. Zie [Gemeenschappelijke parameters](#5-gemeenschappelijke-parameters).
4. **Filters.** Ze beschrijven het object dat je zoekt. Zie [Filters](#6-filters).
5. **Starten** en **Stoppen** starten en stoppen de analyse.
6. **Video.** Tijdens de analyse loopt hier de video, met een rood vizier op de gevonden objecten.
7. **Statusrij.** Voortgang, tellers en de knoppen om de resultaten te openen.
8. **Handleiding** opent deze handleiding. Het menu ernaast wijzigt de **taal** van het programma.

Daaronder, in de voet van het venster, staan het laatste bericht, het gebruikte model en de sneltoetsen.

## 3. De bron kiezen

![De vier bronnen](02-sources.png)

1. **Videobestand.** Typ het pad van de video of kies hem met de knop rechts van het veld. De meest gangbare formaten worden aanvaard: MP4, AVI, MOV, MKV, WEBM. De video wordt van begin tot einde geanalyseerd, sneller dan de werkelijke duur als de computer het aankan.
2. **Bureaublad (live).** Het programma kijkt live naar een volledig beeldscherm. Bij **Beeldscherm** kies je welk: `0` betekent alle beeldschermen samen. **Beelden per seconde** bepaalt hoeveel beelden per seconde worden vastgelegd: 15 is bijna altijd goed.
3. **Bureaublad (gebied).** Zoals de vorige, maar er wordt alleen naar een rechthoek van het scherm gekeken, bijvoorbeeld het venster van een videospeler of van een programma voor camerabewaking. De rechthoek teken je met **Instellen**: zie [Het bureaubladgebied tekenen](#4-het-bureaubladgebied-tekenen).
4. **RTSP-stream.** Het programma maakt verbinding met een IP-camera of een netwerkvideorecorder. Vul in:
   - **Gebruiker** en **Wachtwoord**: de aanmeldgegevens van de camera. Laat ze leeg als ze niet nodig zijn.
   - **Host**: het adres van de camera, bijvoorbeeld `192.168.1.64`.
   - **Poort**: meestal `554`.
   - **Streampad**: het pad van de stream, dat van het merk afhangt. Je vindt het in de handleiding van de camera. Voorbeeld: `Streaming/Channels/101`.

Heb je het volledige adres al, zoals `rtsp://192.168.1.64:554/Streaming/Channels/101`, dan kun je het ongewijzigd in het veld **Host** plakken: poort en streampad worden daaruit overgenomen.

Het wachtwoord wordt versleuteld bewaard met de gegevensbeveiliging van Windows: alleen jouw gebruiker op deze pc kan het lezen. Het verschijnt nooit in het logboek of in het rapport.

Valt de verbinding weg, dan probeert het programma het vanzelf tot vijf keer opnieuw. Lukt dat niet, dan sluit het de analyse af en schrijft het toch het rapport.

## 4. Het bureaubladgebied tekenen

Druk in het tabblad **Bureaublad (gebied)** op **Instellen**. Het venster van MoveSpotter verdwijnt en een donkere sluier bedekt het hele scherm.

![Het gebied tekenen](03-area.png)

1. **De tekst bovenaan** herinnert je eraan wat je moet doen. Hij verdwijnt zodra je begint te slepen.
2. **De rechthoek.** Houd de linkermuisknop ingedrukt op een hoek van het gebied en sleep naar de tegenoverliggende hoek.
3. **De afmeting** in pixels van het gebied dat je tekent.
4. **De hulplijnen** volgen de aanwijzer en helpen bij het uitlijnen. Wanneer je de knop loslaat, is het gebied gekozen en komt het venster van MoveSpotter terug.

Druk op **Esc** of op de rechtermuisknop om te annuleren. Een te kleine rechthoek wordt genegeerd: teken hem gewoon opnieuw.

Het gekozen gebied verschijnt in het veld **Op te nemen gebied** en blijft bewaard. Druk opnieuw op **Instellen** om het te wijzigen: het vorige gebied blijft als referentie getekend.

## 5. Gemeenschappelijke parameters

Ze staan onder de tabbladen en gelden voor elke bron.

| Veld | Waarvoor het dient |
| --- | --- |
| **Uitvoermap** | Waar de fragmenten en het rapport worden bewaard. |
| **Sec. ervoor** | Hoeveel seconden video er worden bewaard vóór het moment waarop het object wordt gevonden. |
| **Sec. erna** | Hoeveel seconden er worden bewaard nadat het object niet meer zichtbaar is. |
| **Model** | Het model dat de objecten herkent. **640 (nauwkeurigst)** ziet kleine en verre objecten beter; **320 (snelst)** is het snelst; **480 (gebalanceerd)** zit ertussenin. |
| **Uitvoering** | **Auto** gebruikt de videokaart als die er is, anders de processor. Met **CPU** of **GPU (DirectML)** kies je zelf. |
| **Preset** | Stelt de twee volgende velden samen in. **Snel**: één beeld op drie, hoge drempel. **Gebalanceerd**: alle beelden, gemiddelde drempel. **Nauwkeurig**: lage drempel, vindt meer maar kan zich vaker vergissen. **Aangepast**: geeft de twee schuifregelaars vrij. |
| **Geanalyseerde beelden** | Hoeveel beelden er worden bekeken: allemaal, of één op twee, drie, vier of vijf. Beelden overslaan maakt de analyse sneller. |
| **Minimale zekerheid** | Hoe zeker het programma moet zijn voordat het een object meetelt. Een lage waarde vindt meer, een hoge vergist zich minder. |

## 6. Filters

De filters beschrijven het object waarin je geïnteresseerd bent. Een object wordt alleen gemeld als het aan **alle** ingestelde filters voldoet. Een filter dat op **willekeurig** blijft staan, wordt niet toegepast.

| Filter | Keuzes |
| --- | --- |
| **Object** | persoon, auto, motor, fiets, vrachtwagen / bestelbus, bus, hond, kat. |
| **Kleur** | wit, zwart, rood, blauw, groen, geel, oranje, grijs, zilver. |
| **Richting** | links → rechts, rechts → links, boven → onder, onder → boven. |
| **Snelheid** | langzaam, met gemiddelde snelheid, snel. |
| **Zone** | links, midden, rechts: het derde deel van het beeld waarin het object zich bevindt. |

De knop met de **×** rechts van de filters zet ze allemaal terug op **willekeurig**.

Enkele dingen om te weten:

- De **kleur** is de overheersende kleur van het object, gemeten over meerdere beelden. Bij weinig licht, weerspiegelingen of tegenlicht kan ze onnauwkeurig zijn: wordt een object niet gevonden, probeer dan het kleurfilter weg te halen.
- De **snelheid** wordt geschat op basis van hoe ver het object in het beeld verschuift, niet in kilometer per uur: ze hangt dus af van de afstand en de beelduitsnede.
- Een object wordt pas beoordeeld wanneer het **helemaal in beeld is**. Zolang het nog vanaf de rand binnenkomt, wacht het programma, want een bestelwagen die half zichtbaar is, kan op een auto lijken.

## 7. De analyse starten

Druk op **Starten** of op de toets **F5**. Na enkele seconden, de tijd om het model te laden, begint de video te lopen.

![Analyse bezig](04-analysis.png)

1. **Het rode vizier** markeert elk object dat aan de filters voldoet en volgt het terwijl het beweegt.
2. **De melding** verschijnt even bij elk nieuw gevonden object, samen met een geluidssignaal.
3. **De tijd** in de video: de positie in het bestand, of de tijd sinds de start als de bron live is.
4. **De voortgang.** Bij livebronnen loopt de balk doorlopend en staat er `LIVE` naast.
5. **De tellers**: positie, geanalyseerde beelden, analysesnelheid, gevonden objecten en bewaarde fragmenten.
6. **Stoppen** (of de toets **Esc**) stopt de analyse. De al bewaarde fragmenten blijven en het rapport wordt toch geschreven.

Bij een bestand eindigt de analyse vanzelf aan het einde van de video. Bij het bureaublad en bij de stream loopt ze door tot je op **Stoppen** drukt.

Tijdens de analyse kun je de bron en de taal niet wijzigen. Sluit je het venster terwijl de analyse bezig is, dan stopt het programma haar, schrijft het rapport en sluit daarna af.

## 8. De resultaten

![De resultaten](05-results.png)

1. **Treffers**: de lijst van de gevonden objecten, met tijd, soort, kleur, snelheid en zone.
2. **Logboek**: wat het programma heeft gedaan, met eventuele fouten.
3. **Map** opent de map met de fragmenten.
4. **Rapport** opent het tekstrapport.
5. **Details** (of de toets **F6**) toont en verbergt het paneel met de lijst en het logboek. Mislukt de analyse, dan gaat het vanzelf open.

In de uitvoermap vind je:

| Bestand | Inhoud |
| --- | --- |
| `naam_match_001.mp4`, `naam_match_002.mp4`… | Eén fragment per passage, met het vizier op de objecten getekend. Komen twee objecten kort na elkaar voorbij, dan belanden ze in hetzelfde fragment. |
| `naam_match_report.txt` | Het rapport: bron, model, gebruikte filters en de lijst van de gevonden objecten met de tijd. |

`naam` is de naam van de geanalyseerde video. Bij livebronnen is het `desktop_`, `area_` of `rtsp_`, gevolgd door datum en tijd van de start, zodat elke analyse haar eigen bestanden heeft.

## 9. Taal en handleiding

Het menu rechtsboven, naast **Handleiding**, wijzigt de taal: italiano, English, Deutsch, Français, Español, Nederlands, Polski, Ελληνικά en Shqip. De taal kies je bij de eerste start en kun je hier op elk moment wijzigen. Het rapport en het logboek worden in de gekozen taal geschreven.

**Handleiding** (of de toets **F1**) opent deze handleiding in de taal van het programma. In het venster van de handleiding leidt de inhoud links naar de hoofdstukken, zoekt **Ctrl+F** in de tekst en opent een klik op een afbeelding die op volledige grootte.

## 10. Sneltoetsen

| Toets | Actie |
| --- | --- |
| **F1** | Opent de handleiding. |
| **F5** | Start de analyse. |
| **Esc** | Stopt de analyse. |
| **F6** | Toont of verbergt Details. |

## 11. Veelvoorkomende problemen

**"Model ontbreekt" verschijnt.** De map `models` staat niet naast `MoveSpotter.exe` of een van de drie bestanden ontbreekt. Zet ze terug op haar plaats.

**De analyse is traag.** Kies een kleiner model, de preset **Snel**, of verhoog de stap bij **Geanalyseerde beelden**. Controleer na de start in de voet van het venster of de uitvoering op `Dml` (videokaart) of `CPU` (processor) loopt.

**Een object wordt niet gevonden.** Haal één filter per keer weg, te beginnen met de kleur, om te zien welk filter het uitsluit. Probeer de preset **Nauwkeurig** en het model **640 (nauwkeurigst)**. Objecten die erg klein, ver weg of gedeeltelijk bedekt zijn, kunnen gemist worden.

**Er worden objecten gemeld die er niets mee te maken hebben.** Verhoog de **Minimale zekerheid** of voeg een filter toe.

**De RTSP-stream gaat niet open.** Controleer adres, poort, streampad en aanmeldgegevens. Ga na of de camera bereikbaar is vanaf het netwerk van de pc en of hetzelfde adres opent in een speler zoals VLC.

**Met het bureaublad wordt niets gevonden.** Controleer of je het juiste beeldscherm of gebied hebt gekozen: in het videopaneel moet verschijnen wat je wilt analyseren.

**Livefragmenten lopen te snel of te traag.** Dat gebeurt wanneer de computer niet alle gevraagde beelden kan analyseren. Verlaag **Beelden per seconde** of kies een kleiner model.

## 12. Licenties en credits

MoveSpotter is vrije software, verspreid onder de GNU GPL versie 3 met aanvullende voorwaarden: de naamsvermelding van de auteur moet behouden blijven en gewijzigde versies moeten een andere naam en een ander logo gebruiken. De modellen in de map `models` zijn YOLOv8m van Ultralytics en hebben een andere licentie, de GNU AGPL versie 3. De details staan in de bestanden `LICENSE`, `NOTICE`, `THIRD_PARTY_LICENSES.md` en `models/NOTICE.md` die met het programma worden meegeleverd.

Auteur: Andrea Cumini — andrea@osintinfo.net — <https://www.osintinfo.net>
