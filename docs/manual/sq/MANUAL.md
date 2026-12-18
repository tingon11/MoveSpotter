# MoveSpotter — Manuali i përdoruesit

MoveSpotter kërkon në një video, në desktop ose në transmetimin e një kamere **objektet në lëvizje që përputhen me filtrat** që zgjidhni: lloji i objektit, ngjyra, drejtimi, shpejtësia dhe zona e kuadrit. Për çdo objekt të gjetur ruan një pjesë të shkurtër videoje, me disa sekonda para dhe pas, dhe në fund shkruan një raport me tekst.

Ky manual përshkruan versionin e kompiluar, `MoveSpotter.exe`. Numrat portokalli mbi figura përputhen me listat e numëruara të tekstit.

## Përmbajtja

- [1. Para se të filloni](#1-para-se-të-filloni)
- [2. Dritarja kryesore](#2-dritarja-kryesore)
- [3. Zgjedhja e burimit](#3-zgjedhja-e-burimit)
- [4. Vizatimi i zonës së desktopit](#4-vizatimi-i-zonës-së-desktopit)
- [5. Parametrat e përbashkët](#5-parametrat-e-përbashkët)
- [6. Filtrat](#6-filtrat)
- [7. Nisja e analizës](#7-nisja-e-analizës)
- [8. Rezultatet](#8-rezultatet)
- [9. Gjuha dhe manuali](#9-gjuha-dhe-manuali)
- [10. Shkurtoret e tastierës](#10-shkurtoret-e-tastierës)
- [11. Probleme të shpeshta](#11-probleme-të-shpeshta)
- [12. Licencat dhe meritat](#12-licencat-dhe-meritat)

---

## 1. Para se të filloni

Ju duhet një kompjuter me Windows 10 ose 11 me 64 bit. MoveSpotter nuk instalohet: është një skedar i vetëm, `MoveSpotter.exe`, që mbahet në një dosje bashkë me dosjen `models`.

```
MoveSpotter\
    MoveSpotter.exe
    models\
        yolov8m_320.onnx
        yolov8m_480.onnx
        yolov8m_640.onnx
```

- **Dosja `models` duhet të jetë pranë skedarit exe.** Ajo përmban tre modelet që njohin objektet. Nëse mungon, në nisjen e analizës shfaqet gabimi **Mungon modeli**.
- **Karta grafike.** Programi përdor kartën grafike të çdo marke (NVIDIA, AMD, Intel, edhe të integruar) përmes DirectX 12. Pa një kartë të përshtatshme përdor procesorin: punon njësoj, por më ngadalë.
- **Cilësimet.** Zgjedhjet e bëra në dritare ruhen në skedarin `config.json` pranë skedarit exe dhe rikthehen në hapjen e radhës.
- **Asnjë e dhënë nuk del nga kompjuteri.** E gjithë analiza bëhet në kompjuterin tuaj.

**Në nisjen e parë** programi kërkon dy gjëra para se të hapet.

![Zgjedhja e gjuhës](00-language.png)

1. **Gjuha.** Shtypni atë që parapëlqeni: mund ta ndryshoni më vonë nga dritarja kryesore.

![Kushtet e përdorimit](00-terms.png)

2. **Kushtet e përdorimit**, në gjuhën e zgjedhur: përshkruajnë përdorimin e lejuar dhe shpjegojnë se programi ofrohet "siç është", pa garanci dhe pa përgjegjësi të autorit. Rrëshqiteni tekstin deri në fund.
3. **Refuzoj** mbyll programin.
4. **Pranoj** aktivizohet vetëm pasi teksti të jetë rrëshqitur deri në fund: shtypeni për të hapur programin.

Zgjedhja mbahet mend: herët e tjera programi hapet drejtpërdrejt. Kushtet shfaqen përsëri vetëm nëse ndryshojnë me një version të ri. Teksti i plotë gjendet edhe në skedarin `TERMS.md`.

## 2. Dritarja kryesore

![Dritarja kryesore](01-main.png)

1. **Skedat e burimeve.** Zgjidhni nga vjen videoja: Skedar video, Desktop (live), Desktop (zonë) ose Transmetim RTSP.
2. **Cilësimet e burimit.** Ndryshojnë sipas skedës së zgjedhur. Shihni [Zgjedhja e burimit](#3-zgjedhja-e-burimit).
3. **Parametrat e përbashkët.** Dosja e daljes, kohëzgjatja e pjesëve, modeli dhe saktësia: vlejnë për të gjitha burimet. Shihni [Parametrat e përbashkët](#5-parametrat-e-përbashkët).
4. **Filtrat.** Përshkruajnë objektin që kërkoni. Shihni [Filtrat](#6-filtrat).
5. **Nis** dhe **Ndal** nisin dhe ndalin analizën.
6. **Videoja.** Gjatë analizës këtu shfaqet videoja, me një shënjestër të kuqe mbi objektet e gjetura.
7. **Rreshti i gjendjes.** Ecuria, numëruesit dhe butonat për të hapur rezultatet.
8. **Manuali** hap këtë manual. Menyja pranë tij ndryshon **gjuhën** e programit.

Më poshtë, në fundin e dritares, shfaqen mesazhi i fundit, modeli në përdorim dhe shkurtoret e tastierës.

## 3. Zgjedhja e burimit

![Katër burimet](02-sources.png)

1. **Skedar video.** Shkruani shtegun e videos ose zgjidheni me butonin në të djathtë të fushës. Pranohen formatet më të zakonshme: MP4, AVI, MOV, MKV, WEBM. Videoja analizohet nga fillimi deri në fund, më shpejt se kohëzgjatja e saj reale nëse kompjuteri e përballon.
2. **Desktop (live).** Programi vëzhgon drejtpërdrejt një monitor të tërë. Te **Monitori** zgjidhni cilin: `0` do të thotë të gjithë monitorët së bashku. **Kuadro për sekondë** tregon sa pamje në sekondë të kapen: 15 mjaftojnë pothuajse gjithmonë.
3. **Desktop (zonë).** Si i mëparshmi, por vëzhgon vetëm një drejtkëndësh të ekranit, për shembull dritaren e një luajtësi videoje ose të një programi vëzhgimi me kamera. Drejtkëndëshi vizatohet me **Konfiguro**: shihni [Vizatimi i zonës së desktopit](#4-vizatimi-i-zonës-së-desktopit).
4. **Transmetim RTSP.** Programi lidhet me një kamerë IP ose me një regjistrues videoje në rrjet. Plotësoni:
   - **Përdoruesi** dhe **Fjalëkalimi**: kredencialet e kamerës. Lërini bosh nëse nuk nevojiten.
   - **Hosti**: adresa e kamerës, për shembull `192.168.1.64`.
   - **Porta**: zakonisht `554`.
   - **Shtegu i transmetimit**: shtegu i transmetimit, që varet nga marka. E gjeni në manualin e kamerës. Shembull: `Streaming/Channels/101`.

Nëse e keni tashmë adresën e plotë, si `rtsp://192.168.1.64:554/Streaming/Channels/101`, mund ta ngjitni ashtu siç është në fushën **Hosti**: porta dhe shtegu i transmetimit merren prej saj.

Fjalëkalimi ruhet i shifruar me mbrojtjen e të dhënave të Windows: mund ta lexojë vetëm përdoruesi juaj në këtë kompjuter. Nuk shfaqet kurrë në regjistër dhe as në raport.

Nëse lidhja ndërpritet, programi provon vetë përsëri deri në pesë herë. Nëse nuk ia del, e mbyll analizën dhe gjithsesi shkruan raportin.

## 4. Vizatimi i zonës së desktopit

Në skedën **Desktop (zonë)** shtypni **Konfiguro**. Dritarja e MoveSpotter fshihet dhe një vel i errët mbulon gjithë ekranin.

![Vizatimi i zonës](03-area.png)

1. **Teksti sipër** kujton çfarë duhet bërë. Zhduket sapo filloni të tërhiqni.
2. **Drejtkëndëshi.** Mbani shtypur butonin e majtë të miut në një cep të zonës dhe tërhiqeni deri në cepin përballë.
3. **Përmasa** në piksela e zonës që po vizatoni.
4. **Vijat ndihmëse** ndjekin treguesin dhe ndihmojnë në drejtvendosje. Kur e lëshoni butonin, zona është zgjedhur dhe dritarja e MoveSpotter kthehet.

Për ta anuluar shtypni **Esc** ose butonin e djathtë të miut. Një drejtkëndësh shumë i vogël shpërfillet: mjafton ta vizatoni përsëri.

Zona e zgjedhur shfaqet në fushën **Zona për t'u kapur** dhe mbetet e ruajtur. Për ta ndryshuar shtypni përsëri **Konfiguro**: zona e mëparshme mbetet e vizatuar si referencë.

## 5. Parametrat e përbashkët

Ndodhen nën skedat dhe vlejnë për çdo burim.

| Fusha | Për çfarë shërben |
| --- | --- |
| **Dosja e daljes** | Ku ruhen pjesët e videos dhe raporti. |
| **Sek. para** | Sa sekonda video të mbahen para çastit kur gjendet objekti. |
| **Sek. pas** | Sa sekonda të mbahen pasi objekti nuk duket më. |
| **Modeli** | Modeli që njeh objektet. **640 (më i sakti)** i sheh më mirë objektet e vogla dhe të largëta; **320 (më i shpejti)** është më i shpejti; **480 (i balancuar)** është në mes. |
| **Ekzekutimi** | **Auto** përdor kartën grafike nëse ka, përndryshe procesorin. Me **CPU** ose **GPU (DirectML)** zgjidhni vetë. |
| **Preset** | Rregullon së bashku dy fushat që vijojnë. **I shpejtë**: një kuadër në tre, prag i lartë. **I balancuar**: të gjitha kuadrot, prag mesatar. **I saktë**: prag i ulët, gjen më shumë por mund të gabojë më shumë. **I personalizuar**: zhbllokon dy rrëshqitësit. |
| **Kuadro të analizuara** | Sa kuadro të shihen: të gjitha, ose një në çdo dy, tre, katër a pesë. Kapërcimi i disave e bën analizën më të shpejtë. |
| **Besueshmëria minimale** | Sa i sigurt duhet të jetë programi para se të marrë parasysh një objekt. Një vlerë e ulët gjen më shumë, një e lartë gabon më pak. |

## 6. Filtrat

Filtrat përshkruajnë objektin që ju intereson. Një objekt sinjalizohet vetëm nëse i plotëson **të gjithë** filtrat e vendosur. Një filtër i lënë te **çfarëdo** nuk zbatohet.

| Filtri | Zgjedhjet |
| --- | --- |
| **Objekti** | person, makinë, motoçikletë, biçikletë, kamion / furgon, autobus, qen, mace. |
| **Ngjyra** | e bardhë, e zezë, e kuqe, blu, e gjelbër, e verdhë, portokalli, gri, e argjendtë. |
| **Drejtimi** | majtas → djathtas, djathtas → majtas, lart → poshtë, poshtë → lart. |
| **Shpejtësia** | ngadalë, me shpejtësi mesatare, shpejt. |
| **Zona** | majtas, qendër, djathtas: e treta e kuadrit ku ndodhet objekti. |

Butoni me **×** në të djathtë të filtrave i kthen të gjithë te **çfarëdo**.

Disa gjëra që duhen ditur:

- **Ngjyra** është ngjyra mbizotëruese e objektit, e matur në disa kuadro. Me pak dritë, me reflektime ose kundër dritës mund të jetë e pasaktë: nëse një objekt nuk gjendet, provoni të hiqni filtrin e ngjyrës.
- **Shpejtësia** vlerësohet nga sa zhvendoset objekti në figurë, jo në kilometra në orë: prandaj varet nga largësia dhe nga kuadri.
- Një objekt vlerësohet vetëm kur ka **hyrë i tëri në kuadër**. Ndërsa është ende duke hyrë nga buza programi pret, sepse një furgon i parë përgjysmë mund të duket si makinë.

## 7. Nisja e analizës

Shtypni **Nis** ose tastin **F5**. Pas disa sekondash, koha për të ngarkuar modelin, videoja fillon të shfaqet.

![Analiza në vazhdim](04-analysis.png)

1. **Shënjestra e kuqe** shënon çdo objekt që i plotëson filtrat dhe e ndjek ndërsa lëviz.
2. **Njoftimi** shfaqet për një çast në çdo objekt të ri të gjetur, bashkë me një sinjal zanor.
3. **Koha** në video: pozicioni në skedar, ose koha e kaluar nga nisja nëse burimi është i drejtpërdrejtë.
4. **Ecuria.** Me burimet e drejtpërdrejta shiriti lëviz pa ndërprerje dhe pranë tij shfaqet `LIVE`.
5. **Numëruesit**: pozicioni, kuadrot e analizuara, shpejtësia e analizës, objektet e gjetura dhe pjesët e ruajtura.
6. **Ndal** (ose tasti **Esc**) ndal analizën. Pjesët e ruajtura tashmë mbeten dhe raporti shkruhet gjithsesi.

Me një skedar analiza mbaron vetë në fund të videos. Me desktopin dhe me transmetimin vazhdon derisa të shtypni **Ndal**.

Gjatë analizës nuk mund të ndryshohen as burimi as gjuha. Nëse e mbyllni dritaren ndërsa analiza është në vazhdim, programi e ndal, shkruan raportin dhe pastaj mbyllet.

## 8. Rezultatet

![Rezultatet](05-results.png)

1. **Përputhjet**: lista e objekteve të gjetura, me kohën, llojin, ngjyrën, shpejtësinë dhe zonën.
2. **Regjistri**: çfarë ka bërë programi, me gabimet e mundshme.
3. **Dosja** hap dosjen me pjesët e videos.
4. **Raporti** hap raportin me tekst.
5. **Detajet** (ose tasti **F6**) shfaq dhe fsheh panelin me listën dhe regjistrin. Nëse analiza dështon, hapet vetë.

Në dosjen e daljes gjeni:

| Skedari | Përmbajtja |
| --- | --- |
| `emri_match_001.mp4`, `emri_match_002.mp4`… | Një pjesë për çdo kalim, me shënjestrën e vizatuar mbi objektet. Nëse dy objekte kalojnë me pak diferencë kohe, përfundojnë në të njëjtën pjesë. |
| `emri_match_report.txt` | Raporti: burimi, modeli, filtrat e përdorur dhe lista e objekteve të gjetura me kohën. |

`emri` është emri i videos së analizuar. Për burimet e drejtpërdrejta është `desktop_`, `area_` ose `rtsp_` i ndjekur nga data dhe ora e nisjes, kështu që çdo analizë ka skedarët e vet.

## 9. Gjuha dhe manuali

Menyja lart djathtas, pranë **Manuali**, ndryshon gjuhën: italiano, English, Deutsch, Français, Español, Nederlands, Polski, Ελληνικά dhe Shqip. Gjuha zgjidhet në nisjen e parë dhe mund të ndryshohet këtu në çdo kohë. Raporti dhe regjistri shkruhen në gjuhën e zgjedhur.

**Manuali** (ose tasti **F1**) hap këtë manual në gjuhën e programit. Në dritaren e manualit përmbajtja në të majtë të çon te kapitujt, **Ctrl+F** kërkon në tekst dhe një klikim mbi një figurë e hap atë në madhësi të plotë.

## 10. Shkurtoret e tastierës

| Tasti | Veprimi |
| --- | --- |
| **F1** | Hap manualin. |
| **F5** | Nis analizën. |
| **Esc** | Ndal analizën. |
| **F6** | Shfaq ose fsheh Detajet. |

## 11. Probleme të shpeshta

**Shfaqet «Mungon modeli».** Dosja `models` nuk është pranë `MoveSpotter.exe` ose mungon njëri nga tre skedarët. Vendoseni përsëri në vendin e vet.

**Analiza është e ngadaltë.** Zgjidhni një model më të vogël, presetin **I shpejtë**, ose rritni hapin te **Kuadro të analizuara**. Pas nisjes, kontrolloni në fundin e dritares nëse ekzekutimi bëhet në `Dml` (karta grafike) apo në `CPU` (procesori).

**Një objekt nuk gjendet.** Hiqni një filtër në çdo herë, duke filluar nga ngjyra, për të kuptuar cili e përjashton. Provoni presetin **I saktë** dhe modelin **640 (më i sakti)**. Objektet shumë të vogla, të largëta ose pjesërisht të mbuluara mund të mos kapen.

**Sinjalizohen objekte që nuk kanë lidhje.** Rritni **Besueshmëria minimale** ose shtoni një filtër.

**Transmetimi RTSP nuk hapet.** Kontrolloni adresën, portën, shtegun e transmetimit dhe kredencialet. Sigurohuni që kamera të jetë e arritshme nga rrjeti i kompjuterit dhe që e njëjta adresë të hapet në një luajtës si VLC.

**Me desktopin nuk gjendet asgjë.** Kontrolloni që keni zgjedhur monitorin ose zonën e duhur: në panelin e videos duhet të shfaqet ajo që doni të analizoni.

**Pjesët e drejtpërdrejta luhen shumë shpejt ose shumë ngadalë.** Ndodh kur kompjuteri nuk arrin të analizojë të gjitha kuadrot e kërkuara. Ulni **Kuadro për sekondë** ose zgjidhni një model më të vogël.

## 12. Licencat dhe meritat

MoveSpotter është program i lirë, i shpërndarë me licencën GNU GPL versioni 3 me kushte shtesë: atribuimi i autorit duhet të ruhet dhe versionet e ndryshuara duhet të përdorin një emër tjetër dhe një logo tjetër. Modelet në dosjen `models` janë YOLOv8m të Ultralytics dhe kanë një licencë tjetër, GNU AGPL versioni 3. Hollësitë gjenden në skedarët `LICENSE`, `NOTICE`, `THIRD_PARTY_LICENSES.md` dhe `models/NOTICE.md` që shpërndahen bashkë me programin.

Autori: Andrea Cumini — andrea@osintinfo.net — <https://www.osintinfo.net>
