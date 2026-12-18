# MoveSpotter — Manuale utente

MoveSpotter cerca in un video, sul desktop o nello stream di una telecamera gli **oggetti in movimento che corrispondono ai filtri** che scegli: tipo di oggetto, colore, direzione, velocità e zona dell'inquadratura. Di ogni oggetto trovato salva un breve spezzone di video, con qualche secondo prima e dopo, e alla fine scrive un rapporto di testo.

Questo manuale descrive la versione compilata, `MoveSpotter.exe`. I numeri arancioni sulle immagini corrispondono agli elenchi numerati del testo.

## Indice

- [1. Prima di iniziare](#1-prima-di-iniziare)
- [2. La finestra principale](#2-la-finestra-principale)
- [3. Scegliere la sorgente](#3-scegliere-la-sorgente)
- [4. Tracciare l'area del desktop](#4-tracciare-larea-del-desktop)
- [5. Parametri comuni](#5-parametri-comuni)
- [6. Filtri](#6-filtri)
- [7. Avviare l'analisi](#7-avviare-lanalisi)
- [8. I risultati](#8-i-risultati)
- [9. Lingua e manuale](#9-lingua-e-manuale)
- [10. Tasti rapidi](#10-tasti-rapidi)
- [11. Problemi frequenti](#11-problemi-frequenti)
- [12. Licenze e crediti](#12-licenze-e-crediti)

---

## 1. Prima di iniziare

Ti serve un PC con Windows 10 o 11 a 64 bit. MoveSpotter non si installa: è un solo file, `MoveSpotter.exe`, da tenere in una cartella insieme alla cartella `models`.

```
MoveSpotter\
    MoveSpotter.exe
    models\
        yolov8m_320.onnx
        yolov8m_480.onnx
        yolov8m_640.onnx
```

- **La cartella `models` deve stare accanto all'exe.** Contiene i tre modelli che riconoscono gli oggetti. Se manca, all'avvio dell'analisi compare l'errore **Modello mancante**.
- **Scheda video.** Il programma usa la scheda video di qualsiasi marca (NVIDIA, AMD, Intel, anche integrata) attraverso DirectX 12. Se non c'è una scheda adatta usa il processore: funziona lo stesso, ma più lentamente.
- **Impostazioni.** Le scelte fatte nella finestra vengono salvate nel file `config.json` accanto all'exe e ritrovate all'apertura successiva.
- **Nessun dato esce dal PC.** L'analisi avviene tutta sul tuo computer.

**Al primo avvio** il programma chiede due cose prima di aprirsi.

![Scelta della lingua](00-language.png)

1. **La lingua.** Premi quella che preferisci: potrai cambiarla in seguito dalla finestra principale.

![Termini d'uso](00-terms.png)

2. **I termini d'uso**, nella lingua scelta: descrivono l'uso consentito e spiegano che il programma è fornito «così com'è», senza garanzie e senza responsabilità dell'autore. Scorri il testo fino in fondo.
3. **Rifiuto** chiude il programma.
4. **Accetto** si attiva solo dopo aver fatto scorrere il testo fino in fondo: premilo per aprire il programma.

La scelta viene ricordata: le volte successive il programma si apre direttamente. I termini vengono riproposti solo se cambiano con una nuova versione. Il testo completo è anche nel file `TERMS.md`.

## 2. La finestra principale

![La finestra principale](01-main.png)

1. **Linguette delle sorgenti.** Scegli da dove arriva il video: File video, Desktop (live), Desktop (area) o Stream RTSP.
2. **Impostazioni della sorgente.** Cambiano secondo la linguetta scelta. Vedi [Scegliere la sorgente](#3-scegliere-la-sorgente).
3. **Parametri comuni.** Cartella di uscita, durata degli spezzoni, modello e precisione: valgono per tutte le sorgenti. Vedi [Parametri comuni](#5-parametri-comuni).
4. **Filtri.** Descrivono l'oggetto che cerchi. Vedi [Filtri](#6-filtri).
5. **Avvia** e **Ferma** fanno partire e fermano l'analisi.
6. **Video.** Durante l'analisi qui scorre il video, con un mirino rosso sugli oggetti trovati.
7. **Riga di stato.** Avanzamento, contatori e i pulsanti per aprire i risultati.
8. **Manuale** apre questo manuale. Il menu accanto cambia la **lingua** del programma.

Sotto, nel piede della finestra, compaiono l'ultimo messaggio, il modello in uso e i tasti rapidi.

## 3. Scegliere la sorgente

![Le quattro sorgenti](02-sources.png)

1. **File video.** Scrivi il percorso del video oppure sceglilo con il pulsante a destra del campo. Sono accettati i formati più comuni: MP4, AVI, MOV, MKV, WEBM. Il video viene analizzato dall'inizio alla fine, più in fretta della sua durata reale se il computer ce la fa.
2. **Desktop (live).** Il programma guarda in diretta un monitor intero. In **Monitor** scegli quale: `0` significa tutti i monitor insieme. **Fotogrammi al secondo** dice quante immagini al secondo catturare: 15 vanno bene quasi sempre.
3. **Desktop (area).** Come il precedente, ma guarda solo un rettangolo dello schermo, per esempio la finestra di un lettore video o di un programma di videosorveglianza. Il rettangolo si traccia con **Configura**: vedi [Tracciare l'area del desktop](#4-tracciare-larea-del-desktop).
4. **Stream RTSP.** Il programma si collega a una telecamera IP o a un videoregistratore di rete. Compila:
   - **Login** e **Password**: le credenziali della telecamera. Lasciali vuoti se non servono.
   - **Host**: l'indirizzo della telecamera, per esempio `192.168.1.64`.
   - **Porta**: di solito `554`.
   - **Flusso**: il percorso dello stream, che dipende dalla marca. Lo trovi nel manuale della telecamera. Esempio: `Streaming/Channels/101`.

Se hai già l'indirizzo completo, del tipo `rtsp://192.168.1.64:554/Streaming/Channels/101`, puoi incollarlo così com'è nel campo **Host**: porta e flusso vengono presi da lì.

La password viene salvata cifrata con la protezione dati di Windows: si può leggere solo dal tuo utente su questo PC. Non compare mai nel registro né nel rapporto.

Se il collegamento cade, il programma riprova da solo fino a cinque volte. Se non ci riesce chiude l'analisi e scrive comunque il rapporto.

## 4. Tracciare l'area del desktop

Nella linguetta **Desktop (area)** premi **Configura**. La finestra di MoveSpotter si nasconde e su tutto lo schermo compare un velo scuro.

![Tracciare l'area](03-area.png)

1. **La scritta in alto** ricorda cosa fare. Scompare appena inizi a trascinare.
2. **Il rettangolo.** Tieni premuto il tasto sinistro del mouse su un angolo dell'area e trascina fino all'angolo opposto.
3. **La misura** in pixel dell'area che stai tracciando.
4. **Le linee guida** seguono il puntatore e aiutano ad allinearsi. Quando rilasci il tasto l'area è scelta e la finestra di MoveSpotter ritorna.

Per annullare premi **Esc** o il tasto destro del mouse. Un rettangolo troppo piccolo viene ignorato: basta tracciarlo di nuovo.

L'area scelta compare nel campo **Area da catturare** e resta salvata. Per cambiarla premi di nuovo **Configura**: l'area di prima resta disegnata come riferimento.

## 5. Parametri comuni

Stanno sotto le linguette e valgono per qualsiasi sorgente.

| Campo | A cosa serve |
| --- | --- |
| **Cartella di uscita** | Dove vengono salvati gli spezzoni e il rapporto. |
| **Sec. prima** | Quanti secondi di video tenere prima del momento in cui l'oggetto viene trovato. |
| **Sec. dopo** | Quanti secondi tenere dopo che l'oggetto non è più visibile. |
| **Modello** | Il modello che riconosce gli oggetti. **640 (più preciso)** vede meglio gli oggetti piccoli e lontani; **320 (più veloce)** è il più rapido; **480 (bilanciato)** sta in mezzo. |
| **Esecuzione** | **Auto** usa la scheda video se c'è, altrimenti il processore. Con **CPU** o **GPU (DirectML)** scegli tu. |
| **Preset** | Regola insieme i due campi che seguono. **Veloce**: un fotogramma su tre, soglia alta. **Bilanciato**: tutti i fotogrammi, soglia media. **Accurato**: soglia bassa, trova di più ma può sbagliare di più. **Personalizzato**: sblocca i due cursori. |
| **Fotogrammi analizzati** | Quanti fotogrammi guardare: tutti, oppure uno ogni due, tre, quattro o cinque. Saltarne alcuni rende l'analisi più veloce. |
| **Confidenza minima** | Quanto il programma deve essere sicuro prima di considerare un oggetto. Un valore basso trova di più, uno alto sbaglia meno. |

## 6. Filtri

I filtri descrivono l'oggetto che ti interessa. Un oggetto viene segnalato solo se rispetta **tutti** i filtri impostati. Lasciando **qualsiasi** un filtro non viene applicato.

| Filtro | Scelte |
| --- | --- |
| **Oggetto** | persona, auto, moto, bicicletta, camion / furgone, autobus, cane, gatto. |
| **Colore** | bianco, nero, rosso, blu, verde, giallo, arancio, grigio, argento. |
| **Direzione** | sinistra → destra, destra → sinistra, alto → basso, basso → alto. |
| **Velocità** | lentamente, a velocità moderata, velocemente. |
| **Zona** | sinistra, centro, destra: il terzo dell'inquadratura in cui si trova l'oggetto. |

Il pulsante con la **×** a destra dei filtri li riporta tutti su **qualsiasi**.

Alcune cose da sapere:

- Il **colore** è quello prevalente dell'oggetto, misurato su più fotogrammi. Con poca luce, riflessi o controluce può essere impreciso: se un oggetto non viene trovato, prova a togliere il filtro del colore.
- La **velocità** è stimata da quanto l'oggetto si sposta nell'immagine, non in chilometri orari: dipende quindi dalla distanza e dall'inquadratura.
- Un oggetto viene valutato solo quando è **entrato tutto nell'inquadratura**. Mentre sta ancora entrando dal bordo il programma aspetta, perché a metà un furgone può sembrare un'auto.

## 7. Avviare l'analisi

Premi **Avvia** o il tasto **F5**. Dopo qualche secondo, il tempo di caricare il modello, il video comincia a scorrere.

![Analisi in corso](04-analysis.png)

1. **Il mirino rosso** segna ogni oggetto che rispetta i filtri e lo segue mentre si muove.
2. **L'avviso** compare per un attimo a ogni nuovo oggetto trovato, insieme a un segnale acustico.
3. **L'orario** nel video: la posizione nel file, oppure il tempo passato dall'avvio se la sorgente è dal vivo.
4. **L'avanzamento.** Con le sorgenti dal vivo la barra scorre di continuo e accanto compare `LIVE`.
5. **I contatori**: posizione, fotogrammi analizzati, velocità di analisi, oggetti trovati e spezzoni salvati.
6. **Ferma** (o il tasto **Esc**) ferma l'analisi. Gli spezzoni già salvati restano e il rapporto viene scritto lo stesso.

Con un file l'analisi finisce da sola alla fine del video. Con il desktop e con lo stream continua finché non premi **Ferma**.

Durante l'analisi non si possono cambiare sorgente né lingua. Se chiudi la finestra mentre l'analisi è in corso, il programma la ferma, scrive il rapporto e poi si chiude.

## 8. I risultati

![I risultati](05-results.png)

1. **Match**: l'elenco degli oggetti trovati, con orario, tipo, colore, velocità e zona.
2. **Registro**: quello che il programma ha fatto, con gli eventuali errori.
3. **Cartella** apre la cartella con gli spezzoni.
4. **Rapporto** apre il rapporto di testo.
5. **Dettagli** (o il tasto **F6**) mostra e nasconde il riquadro con l'elenco e il registro. Se l'analisi fallisce si apre da solo.

Nella cartella di uscita trovi:

| File | Contenuto |
| --- | --- |
| `nome_match_001.mp4`, `nome_match_002.mp4`… | Uno spezzone per ogni passaggio, con il mirino disegnato sugli oggetti. Se due oggetti passano a poca distanza di tempo finiscono nello stesso spezzone. |
| `nome_match_report.txt` | Il rapporto: sorgente, modello, filtri usati e l'elenco degli oggetti trovati con l'orario. |

`nome` è il nome del video analizzato. Per le sorgenti dal vivo è `desktop_`, `area_` o `rtsp_` seguito da data e ora di avvio, così ogni analisi ha i suoi file.

## 9. Lingua e manuale

Il menu in alto a destra, accanto a **Manuale**, cambia la lingua: italiano, English, Deutsch, Français, Español, Nederlands, Polski, Ελληνικά e Shqip. La lingua si sceglie al primo avvio e si può cambiare qui in qualsiasi momento. Il rapporto e il registro sono scritti nella lingua scelta.

**Manuale** (o il tasto **F1**) apre questo manuale nella lingua del programma. Nella finestra del manuale l'indice a sinistra porta ai capitoli, **Ctrl+F** cerca nel testo e un clic su un'immagine la apre a grandezza piena.

## 10. Tasti rapidi

| Tasto | Azione |
| --- | --- |
| **F1** | Apre il manuale. |
| **F5** | Avvia l'analisi. |
| **Esc** | Ferma l'analisi. |
| **F6** | Mostra o nasconde Dettagli. |

## 11. Problemi frequenti

**Compare «Modello mancante».** La cartella `models` non è accanto a `MoveSpotter.exe` oppure manca uno dei tre file. Rimettila al suo posto.

**L'analisi è lenta.** Scegli un modello più piccolo, il preset **Veloce**, oppure aumenta il passo in **Fotogrammi analizzati**. Controlla nel piede della finestra, dopo l'avvio, se l'esecuzione è `Dml` (scheda video) o `CPU` (processore).

**Un oggetto non viene trovato.** Togli un filtro alla volta, cominciando dal colore, per capire quale lo esclude. Prova il preset **Accurato** e il modello **640 (più preciso)**. Oggetti molto piccoli, lontani o coperti in parte possono sfuggire.

**Vengono segnalati oggetti che non c'entrano.** Alza la **Confidenza minima** oppure aggiungi un filtro.

**Lo stream RTSP non si apre.** Controlla indirizzo, porta, percorso del flusso e credenziali. Verifica che la telecamera sia raggiungibile dalla rete del PC e che lo stesso indirizzo si apra in un lettore come VLC.

**Con il desktop non viene trovato nulla.** Controlla di aver scelto il monitor o l'area giusti: nel riquadro del video deve comparire quello che vuoi analizzare.

**Gli spezzoni dal vivo vanno troppo veloci o troppo lenti.** Succede se il computer non riesce ad analizzare tutti i fotogrammi richiesti. Abbassa **Fotogrammi al secondo** o scegli un modello più piccolo.

## 12. Licenze e crediti

MoveSpotter è software libero, distribuito con la licenza GNU GPL versione 3 con termini aggiuntivi: l'attribuzione all'autore va mantenuta e le versioni modificate devono usare un altro nome e un altro logo. I modelli nella cartella `models` sono YOLOv8m di Ultralytics e hanno una licenza diversa, la GNU AGPL versione 3. I dettagli sono nei file `LICENSE`, `NOTICE`, `THIRD_PARTY_LICENSES.md` e `models/NOTICE.md` distribuiti con il programma.

Autore: Andrea Cumini — andrea@osintinfo.net — <https://www.osintinfo.net>
