# MoveSpotter — termini d'uso ed esclusione di responsabilità.  Copyright (C) 2026 Andrea Cumini <andrea@osintinfo.net>
"""Termini d'uso e disclaimer di MoveSpotter, in 9 lingue (stesso sistema di PCSnex).

Vengono mostrati alla prima apertura (welcome.py), nella lingua appena scelta, e l'accettazione
viene salvata in config.json con la versione del testo (TERMS_VERSION) e la data: se la versione
cambia, vengono richiesti di nuovo. Lo stesso testo e' nel file TERMS.md del progetto
(generato da questo modulo: python -m movespotter.terms > TERMS.md).

    text(lang)    -> testo completo nella lingua (it se manca)
    labels(lang)  -> (titolo, Accetto, Rifiuto, Scegli la lingua, nota)
"""
from __future__ import annotations

TERMS_VERSION = "1.0"            # da aumentare quando il testo cambia in modo sostanziale
TERMS_DATE = "2026-12-18"

_IT = """\
TERMINI D'USO ED ESCLUSIONE DI RESPONSABILITÀ — MoveSpotter
Versione {v} del {d}

Leggi con attenzione. Premendo "Accetto" dichiari di aver letto, compreso e accettato integralmente questi termini. Se non li accetti, premi "Rifiuto": il programma si chiude e non puoi usarlo.

1. CHE COS'È MOVESPOTTER
MoveSpotter è un programma per Windows che analizza immagini video: un file, quello che compare sullo schermo del PC (un monitor intero o un'area) oppure lo stream RTSP di una telecamera. Con un modello di riconoscimento automatico cerca gli oggetti in movimento che corrispondono ai filtri scelti (tipo, colore, direzione, velocità, zona), salva brevi spezzoni di video e scrive un rapporto di testo. L'analisi avviene sul tuo computer.

2. USO CONSENTITO E RESPONSABILITÀ DELL'UTENTE
Puoi analizzare solo video, schermi e telecamere che ti appartengono oppure per i quali hai un'autorizzazione esplicita e attuale di chi ne ha diritto. Sei l'unico responsabile di: (a) verificare che l'uso che ne fai sia lecito nel tuo paese e nel luogo delle riprese; (b) rispettare le norme sulla videosorveglianza, sulla protezione dei dati personali, sulla riservatezza, sul diritto d'autore e sul lavoro, e ottenere ogni consenso, informativa o autorizzazione richiesti; (c) custodire e usare correttamente gli spezzoni, i rapporti e le impostazioni salvate, che possono contenere immagini di persone, targhe e altri dati personali. È vietato usare il software per sorvegliare o identificare persone senza una base giuridica, per accedere a telecamere o sistemi senza autorizzazione, per violare diritti altrui o per qualunque scopo illecito. L'autore non controlla e non può controllare l'uso che ne fai.

3. NESSUNA GARANZIA ("AS IS")
NEI LIMITI MASSIMI CONSENTITI DALLA LEGGE APPLICABILE, IL PROGRAMMA È FORNITO "COSÌ COM'È" E "COME DISPONIBILE", SENZA GARANZIA DI ALCUN TIPO, ESPRESSA O IMPLICITA, INCLUSE, A TITOLO ESEMPLIFICATIVO E NON ESAUSTIVO, LE GARANZIE IMPLICITE DI COMMERCIABILITÀ, IDONEITÀ A UNO SCOPO PARTICOLARE, NON VIOLAZIONE DI DIRITTI DI TERZI, ACCURATEZZA, DISPONIBILITÀ E ASSENZA DI ERRORI. L'INTERO RISCHIO RELATIVO ALLA QUALITÀ E ALLE PRESTAZIONI DEL SOFTWARE È A TUO CARICO. In particolare il riconoscimento è automatico e statistico: non si garantisce che tutti gli oggetti vengano trovati, che quelli segnalati siano reali, né che tipo, colore, direzione, velocità, zona e orari indicati siano corretti. Oggetti possono sfuggire ed essere segnalati per errore. I risultati non sono una prova e non sostituiscono la visione del video da parte di una persona.

4. ESCLUSIONE DI RESPONSABILITÀ
IN NESSUN CASO, SALVO QUANTO IMPOSTO INDEROGABILMENTE DALLA LEGGE, L'AUTORE, I COLLABORATORI O I DISTRIBUTORI DEL SOFTWARE POTRANNO ESSERE RITENUTI RESPONSABILI VERSO DI TE O VERSO TERZI PER QUALSIASI DANNO DIRETTO, INDIRETTO, INCIDENTALE, SPECIALE, ESEMPLARE, PUNITIVO O CONSEQUENZIALE (INCLUSI, SENZA LIMITAZIONE, PERDITA O CORRUZIONE DI DATI, PERDITA DI PROFITTI O DI OPPORTUNITÀ, INTERRUZIONE DI ATTIVITÀ, GUASTI O MALFUNZIONAMENTI DEL PC, EVENTI NON RILEVATI O RILEVATI PER ERRORE, SANZIONI, PRETESE DI TERZI) DERIVANTI DALL'USO O DALL'IMPOSSIBILITÀ DI USARE IL SOFTWARE O DA DECISIONI PRESE SULLA BASE DEI SUOI RISULTATI, ANCHE SE AVVISATI DELLA POSSIBILITÀ DI TALI DANNI E QUALUNQUE SIA IL TITOLO DELLA PRETESA (CONTRATTO, ILLECITO, RESPONSABILITÀ OGGETTIVA O ALTRO). Il software non è un sistema di sicurezza, di allarme o di sorveglianza certificato e non va usato dove un mancato o errato rilevamento può causare danni a persone o cose. Nei paesi che non ammettono l'esclusione totale, la responsabilità è limitata nella misura massima consentita.

5. DATI E PRIVACY
Il software funziona in locale: non invia video, immagini, risultati o altri dati all'autore né a servizi esterni. L'unico collegamento di rete è quello verso la telecamera RTSP che indichi tu. Spezzoni e rapporti vengono salvati nella cartella che scegli; le impostazioni stanno nel file config.json accanto al programma, con la password della telecamera cifrata dalla protezione dati di Windows per il tuo utente. Rispetto alle immagini che analizzi e ai file che produci, il titolare del trattamento sei tu.

6. LICENZE E COMPONENTI DI TERZE PARTI
Il programma è distribuito sotto licenza GNU GPL versione 3 con i termini aggiuntivi indicati nel file NOTICE; i modelli di riconoscimento YOLOv8m di Ultralytics sono distribuiti sotto licenza GNU AGPL versione 3; le licenze delle altre componenti sono in THIRD_PARTY_LICENSES.md. Sei tenuto a rispettarle. Questi termini si aggiungono a quelle licenze e non ne limitano i diritti di copia, modifica e ridistribuzione; le clausole 3 e 4 riproducono e integrano le sezioni 15 e 16 della GPL v3.

7. MODIFICHE, LEGGE APPLICABILE E CLAUSOLE FINALI
Questi termini possono essere aggiornati nelle versioni successive del software; alla prima apertura di una versione con termini nuovi ti verranno riproposti. Se una clausola fosse invalida, le altre restano efficaci. Salvo norme inderogabili a tua tutela, si applica la legge italiana.

Premendo "Accetto" confermi di avere letto e accettato tutti i punti precedenti, di usare MoveSpotter solo su video, schermi e telecamere tuoi o con autorizzazione, e di assumerti ogni responsabilità per l'uso che ne fai.
"""

_EN = """\
TERMS OF USE AND DISCLAIMER OF LIABILITY — MoveSpotter
Version {v} of {d}

Please read carefully. By pressing "I accept" you declare that you have read, understood and fully accepted these terms. If you do not accept them, press "I decline": the program closes and you may not use it.

1. WHAT MOVESPOTTER IS
MoveSpotter is a Windows program that analyses video images: a file, what appears on the PC screen (a whole monitor or an area) or the RTSP stream of a camera. Using an automatic recognition model it looks for the moving objects that match the chosen filters (type, colour, direction, speed, zone), saves short video clips and writes a text report. The analysis runs on your computer.

2. PERMITTED USE AND USER RESPONSIBILITY
You may analyse only videos, screens and cameras that you own or for which you hold the explicit and current authorisation of whoever is entitled to give it. You alone are responsible for: (a) verifying that your use is lawful in your country and in the place of the recording; (b) complying with the rules on video surveillance, personal-data protection, confidentiality, copyright and labour law, and obtaining every consent, notice or authorisation required; (c) safeguarding and using correctly the clips, reports and saved settings, which may contain images of people, number plates and other personal data. Using the software to monitor or identify people without a legal basis, to access cameras or systems without authorisation, to infringe others' rights or for any unlawful purpose is forbidden. The author does not and cannot control how you use it.

3. NO WARRANTY ("AS IS")
TO THE MAXIMUM EXTENT PERMITTED BY APPLICABLE LAW, THE PROGRAM IS PROVIDED "AS IS" AND "AS AVAILABLE", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE IMPLIED WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, NON-INFRINGEMENT, ACCURACY, AVAILABILITY AND FREEDOM FROM ERRORS. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. In particular, recognition is automatic and statistical: there is no guarantee that every object is found, that the reported ones are real, or that the type, colour, direction, speed, zone and times shown are correct. Objects can be missed and can be reported by mistake. The results are not evidence and do not replace a person watching the video.

4. LIMITATION OF LIABILITY
IN NO EVENT, UNLESS REQUIRED BY MANDATORY LAW, SHALL THE AUTHOR, THE CONTRIBUTORS OR THE DISTRIBUTORS OF THE SOFTWARE BE LIABLE TO YOU OR TO THIRD PARTIES FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, PUNITIVE OR CONSEQUENTIAL DAMAGES (INCLUDING, WITHOUT LIMITATION, LOSS OR CORRUPTION OF DATA, LOSS OF PROFITS OR OPPORTUNITIES, BUSINESS INTERRUPTION, FAILURES OR MALFUNCTIONS OF THE PC, EVENTS NOT DETECTED OR DETECTED BY MISTAKE, FINES, THIRD-PARTY CLAIMS) ARISING OUT OF THE USE OF OR THE INABILITY TO USE THE SOFTWARE OR OUT OF DECISIONS TAKEN ON THE BASIS OF ITS RESULTS, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGES AND WHATEVER THE BASIS OF THE CLAIM (CONTRACT, TORT, STRICT LIABILITY OR OTHERWISE). The software is not a certified security, alarm or surveillance system and must not be used where a missed or wrong detection could cause harm to people or property. In countries that do not allow a total exclusion, liability is limited to the maximum extent permitted.

5. DATA AND PRIVACY
The software works locally: it sends no video, images, results or other data to the author or to external services. The only network connection is the one to the RTSP camera that you specify. Clips and reports are saved in the folder you choose; the settings are in the config.json file next to the program, with the camera password encrypted by Windows data protection for your user. For the images you analyse and the files you produce, you are the data controller.

6. LICENCES AND THIRD-PARTY COMPONENTS
The program is distributed under the GNU GPL version 3 with the additional terms stated in the NOTICE file; the YOLOv8m recognition models by Ultralytics are distributed under the GNU AGPL version 3; the licences of the other components are in THIRD_PARTY_LICENSES.md. You are required to comply with them. These terms are in addition to those licences and do not limit the rights to copy, modify and redistribute; clauses 3 and 4 reproduce and supplement sections 15 and 16 of the GPL v3.

7. CHANGES, GOVERNING LAW AND FINAL PROVISIONS
These terms may be updated in later versions of the software; the first time you open a version with new terms they will be shown again. If a clause is invalid, the others remain in force. Except for mandatory rules that protect you, Italian law applies.

By pressing "I accept" you confirm that you have read and accepted all the points above, that you will use MoveSpotter only on videos, screens and cameras that are yours or that you are authorised to use, and that you take full responsibility for the use you make of it.
"""

_DE = """\
NUTZUNGSBEDINGUNGEN UND HAFTUNGSAUSSCHLUSS — MoveSpotter
Version {v} vom {d}

Bitte sorgfältig lesen. Mit „Ich akzeptiere“ erklären Sie, diese Bedingungen gelesen, verstanden und vollständig angenommen zu haben. Wenn Sie sie nicht annehmen, drücken Sie „Ich lehne ab“: Das Programm wird beendet und Sie dürfen es nicht verwenden.

1. WAS MOVESPOTTER IST
MoveSpotter ist ein Windows-Programm, das Videobilder analysiert: eine Datei, das, was auf dem Bildschirm des PCs erscheint (ein ganzer Monitor oder ein Bereich), oder den RTSP-Stream einer Kamera. Mit einem Modell zur automatischen Erkennung sucht es bewegte Objekte, die zu den gewählten Filtern passen (Art, Farbe, Richtung, Geschwindigkeit, Bereich), speichert kurze Videoausschnitte und schreibt einen Textbericht. Die Analyse läuft auf Ihrem Computer.

2. ZULÄSSIGE NUTZUNG UND VERANTWORTUNG DES NUTZERS
Sie dürfen nur Videos, Bildschirme und Kameras analysieren, die Ihnen gehören oder für die Sie die ausdrückliche und aktuelle Erlaubnis des Berechtigten haben. Sie allein sind dafür verantwortlich: (a) zu prüfen, dass Ihre Nutzung in Ihrem Land und am Ort der Aufnahme rechtmäßig ist; (b) die Vorschriften zu Videoüberwachung, Datenschutz, Vertraulichkeit, Urheberrecht und Arbeitsrecht einzuhalten und jede erforderliche Einwilligung, Information oder Genehmigung einzuholen; (c) die Ausschnitte, Berichte und gespeicherten Einstellungen, die Bilder von Personen, Kennzeichen und andere personenbezogene Daten enthalten können, sicher aufzubewahren und korrekt zu verwenden. Es ist verboten, die Software zu verwenden, um Personen ohne Rechtsgrundlage zu überwachen oder zu identifizieren, um ohne Erlaubnis auf Kameras oder Systeme zuzugreifen, um Rechte anderer zu verletzen oder zu irgendeinem rechtswidrigen Zweck. Der Autor kontrolliert Ihre Nutzung nicht und kann sie nicht kontrollieren.

3. KEINE GEWÄHRLEISTUNG („AS IS“)
SOWEIT NACH GELTENDEM RECHT ZULÄSSIG, WIRD DAS PROGRAMM „WIE ES IST“ UND „WIE VERFÜGBAR“ BEREITGESTELLT, OHNE JEDE AUSDRÜCKLICHE ODER STILLSCHWEIGENDE GEWÄHRLEISTUNG, EINSCHLIESSLICH, ABER NICHT BESCHRÄNKT AUF DIE STILLSCHWEIGENDEN GEWÄHRLEISTUNGEN DER MARKTGÄNGIGKEIT, DER EIGNUNG FÜR EINEN BESTIMMTEN ZWECK, DER NICHTVERLETZUNG VON RECHTEN DRITTER, DER GENAUIGKEIT, DER VERFÜGBARKEIT UND DER FEHLERFREIHEIT. DAS GESAMTE RISIKO HINSICHTLICH QUALITÄT UND LEISTUNG DER SOFTWARE LIEGT BEI IHNEN. Insbesondere ist die Erkennung automatisch und statistisch: Es wird nicht gewährleistet, dass alle Objekte gefunden werden, dass die gemeldeten Objekte real sind oder dass Art, Farbe, Richtung, Geschwindigkeit, Bereich und angegebene Zeiten korrekt sind. Objekte können übersehen und irrtümlich gemeldet werden. Die Ergebnisse sind kein Beweis und ersetzen nicht die Sichtung des Videos durch eine Person.

4. HAFTUNGSAUSSCHLUSS
SOWEIT NICHT ZWINGENDES RECHT ETWAS ANDERES VORSCHREIBT, HAFTEN DER AUTOR, DIE MITWIRKENDEN ODER DIE VERTREIBER DER SOFTWARE IN KEINEM FALL GEGENÜBER IHNEN ODER DRITTEN FÜR DIREKTE, INDIREKTE, BEILÄUFIGE, BESONDERE, EXEMPLARISCHE, STRAFENDE ODER FOLGESCHÄDEN (EINSCHLIESSLICH, OHNE EINSCHRÄNKUNG, VERLUST ODER BESCHÄDIGUNG VON DATEN, ENTGANGENEM GEWINN ODER ENTGANGENEN CHANCEN, BETRIEBSUNTERBRECHUNG, AUSFÄLLEN ODER FEHLFUNKTIONEN DES PCS, NICHT ODER IRRTÜMLICH ERKANNTEN EREIGNISSEN, SANKTIONEN, ANSPRÜCHEN DRITTER), DIE AUS DER NUTZUNG ODER DER UNMÖGLICHKEIT DER NUTZUNG DER SOFTWARE ODER AUS ENTSCHEIDUNGEN AUF GRUNDLAGE IHRER ERGEBNISSE ENTSTEHEN, AUCH WENN AUF DIE MÖGLICHKEIT SOLCHER SCHÄDEN HINGEWIESEN WURDE UND UNABHÄNGIG VOM RECHTSGRUND DES ANSPRUCHS (VERTRAG, UNERLAUBTE HANDLUNG, GEFÄHRDUNGSHAFTUNG ODER SONSTIGES). Die Software ist kein zertifiziertes Sicherheits-, Alarm- oder Überwachungssystem und darf nicht dort eingesetzt werden, wo eine ausbleibende oder falsche Erkennung Personen- oder Sachschäden verursachen kann. In Ländern, die einen vollständigen Ausschluss nicht zulassen, ist die Haftung im größtmöglichen zulässigen Umfang beschränkt.

5. DATEN UND DATENSCHUTZ
Die Software arbeitet lokal: Sie sendet weder Videos, Bilder, Ergebnisse noch andere Daten an den Autor oder an externe Dienste. Die einzige Netzwerkverbindung ist die zu der von Ihnen angegebenen RTSP-Kamera. Ausschnitte und Berichte werden in dem von Ihnen gewählten Ordner gespeichert; die Einstellungen stehen in der Datei config.json neben dem Programm, wobei das Kamerapasswort durch den Windows-Datenschutz für Ihren Benutzer verschlüsselt ist. Für die Bilder, die Sie analysieren, und die Dateien, die Sie erzeugen, sind Sie der Verantwortliche im Sinne des Datenschutzrechts.

6. LIZENZEN UND KOMPONENTEN DRITTER
Das Programm wird unter der GNU GPL Version 3 mit den in der Datei NOTICE genannten zusätzlichen Bedingungen vertrieben; die Erkennungsmodelle YOLOv8m von Ultralytics werden unter der GNU AGPL Version 3 vertrieben; die Lizenzen der übrigen Komponenten stehen in THIRD_PARTY_LICENSES.md. Sie sind verpflichtet, sie einzuhalten. Diese Bedingungen gelten zusätzlich zu diesen Lizenzen und schränken die Rechte zum Kopieren, Ändern und Weitergeben nicht ein; die Klauseln 3 und 4 geben die Abschnitte 15 und 16 der GPL v3 wieder und ergänzen sie.

7. ÄNDERUNGEN, ANWENDBARES RECHT UND SCHLUSSBESTIMMUNGEN
Diese Bedingungen können in späteren Versionen der Software aktualisiert werden; beim ersten Öffnen einer Version mit neuen Bedingungen werden sie erneut angezeigt. Ist eine Klausel unwirksam, bleiben die übrigen wirksam. Vorbehaltlich zwingender Vorschriften zu Ihrem Schutz gilt italienisches Recht.

Mit „Ich akzeptiere“ bestätigen Sie, alle vorstehenden Punkte gelesen und angenommen zu haben, MoveSpotter nur für eigene Videos, Bildschirme und Kameras oder mit Erlaubnis zu verwenden und die volle Verantwortung für Ihre Nutzung zu übernehmen.
"""

_FR = """\
CONDITIONS D'UTILISATION ET EXCLUSION DE RESPONSABILITÉ — MoveSpotter
Version {v} du {d}

Veuillez lire attentivement. En appuyant sur « J'accepte », vous déclarez avoir lu, compris et accepté intégralement ces conditions. Si vous ne les acceptez pas, appuyez sur « Je refuse » : le programme se ferme et vous ne pouvez pas l'utiliser.

1. CE QU'EST MOVESPOTTER
MoveSpotter est un programme pour Windows qui analyse des images vidéo : un fichier, ce qui apparaît à l'écran du PC (un écran entier ou une zone) ou le flux RTSP d'une caméra. À l'aide d'un modèle de reconnaissance automatique, il cherche les objets en mouvement qui correspondent aux filtres choisis (type, couleur, direction, vitesse, zone), enregistre de courts extraits vidéo et écrit un rapport texte. L'analyse se fait sur votre ordinateur.

2. UTILISATION AUTORISÉE ET RESPONSABILITÉ DE L'UTILISATEUR
Vous ne pouvez analyser que des vidéos, des écrans et des caméras qui vous appartiennent ou pour lesquels vous disposez de l'autorisation explicite et actuelle de la personne habilitée à la donner. Vous êtes seul responsable de : (a) vérifier que votre utilisation est licite dans votre pays et sur le lieu des prises de vue ; (b) respecter les règles relatives à la vidéosurveillance, à la protection des données personnelles, à la confidentialité, au droit d'auteur et au droit du travail, et obtenir tout consentement, information ou autorisation requis ; (c) conserver et utiliser correctement les extraits, les rapports et les réglages enregistrés, qui peuvent contenir des images de personnes, des plaques d'immatriculation et d'autres données personnelles. Il est interdit d'utiliser le logiciel pour surveiller ou identifier des personnes sans base juridique, pour accéder à des caméras ou à des systèmes sans autorisation, pour porter atteinte aux droits d'autrui ou à toute fin illicite. L'auteur ne contrôle pas et ne peut pas contrôler l'usage que vous en faites.

3. AUCUNE GARANTIE (« AS IS »)
DANS TOUTE LA MESURE PERMISE PAR LA LOI APPLICABLE, LE PROGRAMME EST FOURNI « EN L'ÉTAT » ET « SELON DISPONIBILITÉ », SANS GARANTIE D'AUCUNE SORTE, EXPRESSE OU IMPLICITE, Y COMPRIS, SANS S'Y LIMITER, LES GARANTIES IMPLICITES DE QUALITÉ MARCHANDE, D'ADÉQUATION À UN USAGE PARTICULIER, D'ABSENCE DE CONTREFAÇON, D'EXACTITUDE, DE DISPONIBILITÉ ET D'ABSENCE D'ERREURS. L'INTÉGRALITÉ DU RISQUE LIÉ À LA QUALITÉ ET AUX PERFORMANCES DU LOGICIEL EST À VOTRE CHARGE. En particulier, la reconnaissance est automatique et statistique : il n'est pas garanti que tous les objets soient trouvés, que ceux signalés soient réels, ni que le type, la couleur, la direction, la vitesse, la zone et les heures indiqués soient exacts. Des objets peuvent échapper à la détection et être signalés par erreur. Les résultats ne constituent pas une preuve et ne remplacent pas le visionnage de la vidéo par une personne.

4. EXCLUSION DE RESPONSABILITÉ
EN AUCUN CAS, SAUF DISPOSITION IMPÉRATIVE DE LA LOI, L'AUTEUR, LES CONTRIBUTEURS OU LES DISTRIBUTEURS DU LOGICIEL NE POURRONT ÊTRE TENUS RESPONSABLES ENVERS VOUS OU ENVERS DES TIERS DE TOUT DOMMAGE DIRECT, INDIRECT, ACCESSOIRE, SPÉCIAL, EXEMPLAIRE, PUNITIF OU CONSÉCUTIF (Y COMPRIS, SANS LIMITATION, PERTE OU CORRUPTION DE DONNÉES, PERTE DE PROFITS OU D'OPPORTUNITÉS, INTERRUPTION D'ACTIVITÉ, PANNES OU DYSFONCTIONNEMENTS DU PC, ÉVÉNEMENTS NON DÉTECTÉS OU DÉTECTÉS PAR ERREUR, SANCTIONS, RÉCLAMATIONS DE TIERS) RÉSULTANT DE L'UTILISATION OU DE L'IMPOSSIBILITÉ D'UTILISER LE LOGICIEL OU DE DÉCISIONS PRISES SUR LA BASE DE SES RÉSULTATS, MÊME S'ILS ONT ÉTÉ AVERTIS DE LA POSSIBILITÉ DE TELS DOMMAGES ET QUEL QUE SOIT LE FONDEMENT DE LA RÉCLAMATION (CONTRAT, DÉLIT, RESPONSABILITÉ SANS FAUTE OU AUTRE). Le logiciel n'est pas un système de sécurité, d'alarme ou de surveillance certifié et ne doit pas être utilisé là où une détection manquée ou erronée peut causer des dommages aux personnes ou aux biens. Dans les pays qui n'admettent pas l'exclusion totale, la responsabilité est limitée dans toute la mesure permise.

5. DONNÉES ET VIE PRIVÉE
Le logiciel fonctionne en local : il n'envoie ni vidéos, ni images, ni résultats, ni autres données à l'auteur ou à des services externes. La seule connexion réseau est celle vers la caméra RTSP que vous indiquez. Les extraits et les rapports sont enregistrés dans le dossier que vous choisissez ; les réglages se trouvent dans le fichier config.json à côté du programme, le mot de passe de la caméra étant chiffré par la protection des données de Windows pour votre utilisateur. Pour les images que vous analysez et les fichiers que vous produisez, le responsable du traitement, c'est vous.

6. LICENCES ET COMPOSANTS TIERS
Le programme est distribué sous la licence GNU GPL version 3 avec les conditions supplémentaires indiquées dans le fichier NOTICE ; les modèles de reconnaissance YOLOv8m d'Ultralytics sont distribués sous la licence GNU AGPL version 3 ; les licences des autres composants figurent dans THIRD_PARTY_LICENSES.md. Vous êtes tenu de les respecter. Ces conditions s'ajoutent à ces licences et n'en limitent pas les droits de copie, de modification et de redistribution ; les clauses 3 et 4 reprennent et complètent les sections 15 et 16 de la GPL v3.

7. MODIFICATIONS, DROIT APPLICABLE ET DISPOSITIONS FINALES
Ces conditions peuvent être mises à jour dans les versions ultérieures du logiciel ; à la première ouverture d'une version comportant de nouvelles conditions, elles vous seront présentées à nouveau. Si une clause est invalide, les autres restent en vigueur. Sous réserve des règles impératives qui vous protègent, le droit italien s'applique.

En appuyant sur « J'accepte », vous confirmez avoir lu et accepté tous les points précédents, n'utiliser MoveSpotter que sur des vidéos, des écrans et des caméras qui vous appartiennent ou avec autorisation, et assumer l'entière responsabilité de l'usage que vous en faites.
"""

_ES = """\
TÉRMINOS DE USO Y EXCLUSIÓN DE RESPONSABILIDAD — MoveSpotter
Versión {v} del {d}

Lea con atención. Al pulsar «Acepto» declara haber leído, comprendido y aceptado íntegramente estos términos. Si no los acepta, pulse «Rechazo»: el programa se cierra y no puede usarlo.

1. QUÉ ES MOVESPOTTER
MoveSpotter es un programa para Windows que analiza imágenes de vídeo: un archivo, lo que aparece en la pantalla del PC (un monitor entero o un área) o el flujo RTSP de una cámara. Con un modelo de reconocimiento automático busca los objetos en movimiento que coinciden con los filtros elegidos (tipo, color, dirección, velocidad, zona), guarda fragmentos breves de vídeo y escribe un informe de texto. El análisis se realiza en su ordenador.

2. USO PERMITIDO Y RESPONSABILIDAD DEL USUARIO
Solo puede analizar vídeos, pantallas y cámaras que le pertenezcan o para los que tenga la autorización expresa y vigente de quien tenga derecho a darla. Usted es el único responsable de: (a) comprobar que el uso que hace es lícito en su país y en el lugar de la grabación; (b) cumplir las normas sobre videovigilancia, protección de datos personales, confidencialidad, derechos de autor y derecho laboral, y obtener todo consentimiento, información o autorización exigidos; (c) custodiar y usar correctamente los fragmentos, los informes y los ajustes guardados, que pueden contener imágenes de personas, matrículas y otros datos personales. Queda prohibido usar el software para vigilar o identificar a personas sin base jurídica, para acceder a cámaras o sistemas sin autorización, para vulnerar derechos ajenos o para cualquier fin ilícito. El autor no controla ni puede controlar el uso que usted haga.

3. SIN GARANTÍA («AS IS»)
EN LA MÁXIMA MEDIDA PERMITIDA POR LA LEY APLICABLE, EL PROGRAMA SE PROPORCIONA «TAL CUAL» Y «SEGÚN DISPONIBILIDAD», SIN GARANTÍA DE NINGÚN TIPO, EXPRESA O IMPLÍCITA, INCLUIDAS, A TÍTULO ENUNCIATIVO Y NO LIMITATIVO, LAS GARANTÍAS IMPLÍCITAS DE COMERCIABILIDAD, IDONEIDAD PARA UN FIN DETERMINADO, NO INFRACCIÓN DE DERECHOS DE TERCEROS, EXACTITUD, DISPONIBILIDAD Y AUSENCIA DE ERRORES. TODO EL RIESGO RELATIVO A LA CALIDAD Y AL RENDIMIENTO DEL SOFTWARE CORRE DE SU CUENTA. En particular, el reconocimiento es automático y estadístico: no se garantiza que se encuentren todos los objetos, que los señalados sean reales, ni que el tipo, el color, la dirección, la velocidad, la zona y las horas indicados sean correctos. Puede haber objetos que pasen inadvertidos y otros señalados por error. Los resultados no constituyen una prueba y no sustituyen el visionado del vídeo por una persona.

4. EXCLUSIÓN DE RESPONSABILIDAD
EN NINGÚN CASO, SALVO LO QUE IMPONGA IMPERATIVAMENTE LA LEY, EL AUTOR, LOS COLABORADORES O LOS DISTRIBUIDORES DEL SOFTWARE SERÁN RESPONSABLES ANTE USTED O ANTE TERCEROS POR NINGÚN DAÑO DIRECTO, INDIRECTO, INCIDENTAL, ESPECIAL, EJEMPLAR, PUNITIVO O CONSECUENTE (INCLUIDOS, SIN LIMITACIÓN, PÉRDIDA O CORRUPCIÓN DE DATOS, PÉRDIDA DE BENEFICIOS O DE OPORTUNIDADES, INTERRUPCIÓN DE LA ACTIVIDAD, AVERÍAS O FALLOS DEL PC, EVENTOS NO DETECTADOS O DETECTADOS POR ERROR, SANCIONES, RECLAMACIONES DE TERCEROS) DERIVADOS DEL USO O DE LA IMPOSIBILIDAD DE USAR EL SOFTWARE O DE DECISIONES TOMADAS A PARTIR DE SUS RESULTADOS, AUNQUE HAYAN SIDO ADVERTIDOS DE LA POSIBILIDAD DE TALES DAÑOS Y CUALQUIERA QUE SEA EL FUNDAMENTO DE LA RECLAMACIÓN (CONTRATO, ILÍCITO, RESPONSABILIDAD OBJETIVA U OTRO). El software no es un sistema de seguridad, de alarma ni de vigilancia certificado y no debe usarse donde una detección omitida o errónea pueda causar daños a personas o bienes. En los países que no admiten la exclusión total, la responsabilidad se limita en la máxima medida permitida.

5. DATOS Y PRIVACIDAD
El software funciona en local: no envía vídeos, imágenes, resultados ni otros datos al autor ni a servicios externos. La única conexión de red es la que va a la cámara RTSP que usted indique. Los fragmentos y los informes se guardan en la carpeta que usted elija; los ajustes están en el archivo config.json junto al programa, con la contraseña de la cámara cifrada por la protección de datos de Windows para su usuario. Respecto de las imágenes que analiza y de los archivos que genera, el responsable del tratamiento es usted.

6. LICENCIAS Y COMPONENTES DE TERCEROS
El programa se distribuye bajo la licencia GNU GPL versión 3 con los términos adicionales indicados en el archivo NOTICE; los modelos de reconocimiento YOLOv8m de Ultralytics se distribuyen bajo la licencia GNU AGPL versión 3; las licencias de los demás componentes están en THIRD_PARTY_LICENSES.md. Usted está obligado a respetarlas. Estos términos se añaden a dichas licencias y no limitan sus derechos de copia, modificación y redistribución; las cláusulas 3 y 4 reproducen y complementan las secciones 15 y 16 de la GPL v3.

7. MODIFICACIONES, LEY APLICABLE Y CLÁUSULAS FINALES
Estos términos pueden actualizarse en versiones posteriores del software; la primera vez que abra una versión con términos nuevos se le volverán a presentar. Si alguna cláusula fuera inválida, las demás seguirán vigentes. Salvo normas imperativas que le protejan, se aplica la ley italiana.

Al pulsar «Acepto» confirma haber leído y aceptado todos los puntos anteriores, usar MoveSpotter solo con vídeos, pantallas y cámaras propios o con autorización, y asumir toda la responsabilidad por el uso que haga de él.
"""

_NL = """\
GEBRUIKSVOORWAARDEN EN UITSLUITING VAN AANSPRAKELIJKHEID — MoveSpotter
Versie {v} van {d}

Lees aandachtig. Door op "Ik accepteer" te drukken verklaart u deze voorwaarden te hebben gelezen, begrepen en volledig aanvaard. Aanvaardt u ze niet, druk dan op "Ik weiger": het programma sluit af en u mag het niet gebruiken.

1. WAT MOVESPOTTER IS
MoveSpotter is een Windows-programma dat videobeelden analyseert: een bestand, wat op het scherm van de pc verschijnt (een volledig beeldscherm of een gebied) of de RTSP-stream van een camera. Met een model voor automatische herkenning zoekt het bewegende objecten die voldoen aan de gekozen filters (soort, kleur, richting, snelheid, zone), bewaart het korte videofragmenten en schrijft het een tekstrapport. De analyse gebeurt op uw computer.

2. TOEGESTAAN GEBRUIK EN VERANTWOORDELIJKHEID VAN DE GEBRUIKER
U mag alleen video's, schermen en camera's analyseren die van u zijn of waarvoor u de uitdrukkelijke en actuele toestemming hebt van wie daartoe bevoegd is. U alleen bent verantwoordelijk voor: (a) het nagaan dat uw gebruik rechtmatig is in uw land en op de plaats van de opname; (b) het naleven van de regels inzake cameratoezicht, bescherming van persoonsgegevens, vertrouwelijkheid, auteursrecht en arbeidsrecht, en het verkrijgen van elke vereiste toestemming, kennisgeving of machtiging; (c) het veilig bewaren en correct gebruiken van de fragmenten, rapporten en bewaarde instellingen, die beelden van personen, kentekens en andere persoonsgegevens kunnen bevatten. Het is verboden de software te gebruiken om personen zonder rechtsgrond te bewaken of te identificeren, om zonder toestemming toegang te krijgen tot camera's of systemen, om rechten van anderen te schenden of voor enig onrechtmatig doel. De auteur controleert uw gebruik niet en kan dat ook niet.

3. GEEN GARANTIE ("AS IS")
VOOR ZOVER MAXIMAAL TOEGESTAAN DOOR HET TOEPASSELIJKE RECHT WORDT HET PROGRAMMA GELEVERD "ZOALS HET IS" EN "ZOALS BESCHIKBAAR", ZONDER ENIGE GARANTIE, UITDRUKKELIJK OF STILZWIJGEND, MET INBEGRIP VAN, MAAR NIET BEPERKT TOT, DE STILZWIJGENDE GARANTIES VAN VERHANDELBAARHEID, GESCHIKTHEID VOOR EEN BEPAALD DOEL, NIET-INBREUK OP RECHTEN VAN DERDEN, NAUWKEURIGHEID, BESCHIKBAARHEID EN FOUTLOOSHEID. HET VOLLEDIGE RISICO MET BETREKKING TOT DE KWALITEIT EN DE PRESTATIES VAN DE SOFTWARE LIGT BIJ U. In het bijzonder is de herkenning automatisch en statistisch: er wordt niet gegarandeerd dat alle objecten worden gevonden, dat de gemelde objecten echt zijn, of dat de aangegeven soort, kleur, richting, snelheid, zone en tijden juist zijn. Objecten kunnen worden gemist en ten onrechte worden gemeld. De resultaten zijn geen bewijs en vervangen niet het bekijken van de video door een persoon.

4. UITSLUITING VAN AANSPRAKELIJKHEID
IN GEEN GEVAL, BEHALVE VOOR ZOVER DWINGEND RECHT ANDERS BEPAALT, ZIJN DE AUTEUR, DE MEDEWERKERS OF DE DISTRIBUTEURS VAN DE SOFTWARE TEGENOVER U OF DERDEN AANSPRAKELIJK VOOR ENIGE DIRECTE, INDIRECTE, INCIDENTELE, BIJZONDERE, EXEMPLAIRE, PUNITIEVE OF GEVOLGSCHADE (MET INBEGRIP VAN, ZONDER BEPERKING, VERLIES OF BESCHADIGING VAN GEGEVENS, GEDERFDE WINST OF GEMISTE KANSEN, BEDRIJFSONDERBREKING, STORINGEN OF DEFECTEN VAN DE PC, NIET OF TEN ONRECHTE GEDETECTEERDE GEBEURTENISSEN, SANCTIES, VORDERINGEN VAN DERDEN) DIE VOORTVLOEIT UIT HET GEBRUIK OF DE ONMOGELIJKHEID VAN GEBRUIK VAN DE SOFTWARE OF UIT BESLISSINGEN OP BASIS VAN DE RESULTATEN ERVAN, OOK INDIEN OP DE MOGELIJKHEID VAN DERGELIJKE SCHADE IS GEWEZEN EN ONGEACHT DE GRONDSLAG VAN DE VORDERING (CONTRACT, ONRECHTMATIGE DAAD, RISICOAANSPRAKELIJKHEID OF ANDERSZINS). De software is geen gecertificeerd beveiligings-, alarm- of bewakingssysteem en mag niet worden gebruikt waar een gemiste of foutieve detectie schade aan personen of zaken kan veroorzaken. In landen die geen volledige uitsluiting toestaan, is de aansprakelijkheid beperkt tot het maximaal toegestane.

5. GEGEVENS EN PRIVACY
De software werkt lokaal: ze verstuurt geen video's, beelden, resultaten of andere gegevens naar de auteur of naar externe diensten. De enige netwerkverbinding is die met de RTSP-camera die u opgeeft. Fragmenten en rapporten worden bewaard in de map die u kiest; de instellingen staan in het bestand config.json naast het programma, waarbij het wachtwoord van de camera door de gegevensbeveiliging van Windows voor uw gebruiker is versleuteld. Voor de beelden die u analyseert en de bestanden die u maakt, bent u de verwerkingsverantwoordelijke.

6. LICENTIES EN COMPONENTEN VAN DERDEN
Het programma wordt verspreid onder de GNU GPL versie 3 met de aanvullende voorwaarden in het bestand NOTICE; de herkenningsmodellen YOLOv8m van Ultralytics worden verspreid onder de GNU AGPL versie 3; de licenties van de overige componenten staan in THIRD_PARTY_LICENSES.md. U bent verplicht ze na te leven. Deze voorwaarden komen boven op die licenties en beperken de rechten op kopiëren, wijzigen en verspreiden niet; de clausules 3 en 4 geven de artikelen 15 en 16 van de GPL v3 weer en vullen ze aan.

7. WIJZIGINGEN, TOEPASSELIJK RECHT EN SLOTBEPALINGEN
Deze voorwaarden kunnen in latere versies van de software worden bijgewerkt; bij de eerste keer openen van een versie met nieuwe voorwaarden worden ze opnieuw getoond. Is een clausule ongeldig, dan blijven de andere van kracht. Behoudens dwingende regels die u beschermen, is het Italiaanse recht van toepassing.

Door op "Ik accepteer" te drukken bevestigt u dat u alle bovenstaande punten hebt gelezen en aanvaard, dat u MoveSpotter alleen gebruikt voor eigen video's, schermen en camera's of met toestemming, en dat u de volledige verantwoordelijkheid voor uw gebruik op u neemt.
"""

_PL = """\
WARUNKI UŻYTKOWANIA I WYŁĄCZENIE ODPOWIEDZIALNOŚCI — MoveSpotter
Wersja {v} z dnia {d}

Przeczytaj uważnie. Naciskając „Akceptuję”, oświadczasz, że przeczytałeś, zrozumiałeś i w całości zaakceptowałeś niniejsze warunki. Jeśli ich nie akceptujesz, naciśnij „Odrzucam”: program zostanie zamknięty i nie możesz z niego korzystać.

1. CZYM JEST MOVESPOTTER
MoveSpotter to program dla systemu Windows, który analizuje obraz wideo: plik, to, co widać na ekranie komputera (cały monitor lub obszar), albo strumień RTSP z kamery. Za pomocą modelu automatycznego rozpoznawania wyszukuje poruszające się obiekty, które pasują do wybranych filtrów (rodzaj, kolor, kierunek, prędkość, strefa), zapisuje krótkie fragmenty wideo i tworzy raport tekstowy. Analiza odbywa się na twoim komputerze.

2. DOZWOLONE UŻYCIE I ODPOWIEDZIALNOŚĆ UŻYTKOWNIKA
Możesz analizować wyłącznie nagrania, ekrany i kamery, które należą do ciebie albo na których analizę masz wyraźną i aktualną zgodę osoby uprawnionej. Wyłącznie ty odpowiadasz za: (a) sprawdzenie, czy twoje użycie jest zgodne z prawem w twoim kraju i w miejscu nagrania; (b) przestrzeganie przepisów o monitoringu wizyjnym, ochronie danych osobowych, poufności, prawie autorskim i prawie pracy oraz uzyskanie każdej wymaganej zgody, informacji lub zezwolenia; (c) bezpieczne przechowywanie i prawidłowe wykorzystanie fragmentów, raportów i zapisanych ustawień, które mogą zawierać wizerunki osób, tablice rejestracyjne i inne dane osobowe. Zabronione jest używanie oprogramowania do nadzorowania lub identyfikowania osób bez podstawy prawnej, do uzyskiwania dostępu do kamer lub systemów bez zezwolenia, do naruszania cudzych praw lub w jakimkolwiek celu niezgodnym z prawem. Autor nie kontroluje i nie może kontrolować sposobu, w jaki z niego korzystasz.

3. BRAK GWARANCJI („AS IS”)
W NAJSZERSZYM ZAKRESIE DOZWOLONYM PRZEZ OBOWIĄZUJĄCE PRAWO PROGRAM JEST DOSTARCZANY „TAKI, JAKI JEST” I „W MIARĘ DOSTĘPNOŚCI”, BEZ JAKIEJKOLWIEK GWARANCJI, WYRAŹNEJ LUB DOROZUMIANEJ, W TYM MIĘDZY INNYMI DOROZUMIANYCH GWARANCJI PRZYDATNOŚCI HANDLOWEJ, PRZYDATNOŚCI DO OKREŚLONEGO CELU, NIENARUSZANIA PRAW OSÓB TRZECICH, DOKŁADNOŚCI, DOSTĘPNOŚCI I BRAKU BŁĘDÓW. CAŁE RYZYKO ZWIĄZANE Z JAKOŚCIĄ I DZIAŁANIEM OPROGRAMOWANIA PONOSISZ TY. W szczególności rozpoznawanie jest automatyczne i statystyczne: nie gwarantuje się, że wszystkie obiekty zostaną znalezione, że zgłoszone obiekty są rzeczywiste ani że podane rodzaj, kolor, kierunek, prędkość, strefa i czas są prawidłowe. Obiekty mogą zostać pominięte lub zgłoszone omyłkowo. Wyniki nie stanowią dowodu i nie zastępują obejrzenia nagrania przez człowieka.

4. WYŁĄCZENIE ODPOWIEDZIALNOŚCI
W ŻADNYM WYPADKU, Z WYJĄTKIEM SYTUACJI BEZWZGLĘDNIE WYMAGANYCH PRZEZ PRAWO, AUTOR, WSPÓŁTWÓRCY ANI DYSTRYBUTORZY OPROGRAMOWANIA NIE PONOSZĄ ODPOWIEDZIALNOŚCI WOBEC CIEBIE ANI OSÓB TRZECICH ZA JAKIEKOLWIEK SZKODY BEZPOŚREDNIE, POŚREDNIE, PRZYPADKOWE, SZCZEGÓLNE, PRZYKŁADOWE, KARNE LUB WYNIKOWE (W TYM MIĘDZY INNYMI UTRATĘ LUB USZKODZENIE DANYCH, UTRATĘ ZYSKÓW LUB MOŻLIWOŚCI, PRZERWĘ W DZIAŁALNOŚCI, AWARIE LUB NIEPRAWIDŁOWE DZIAŁANIE KOMPUTERA, ZDARZENIA NIEWYKRYTE LUB WYKRYTE OMYŁKOWO, KARY, ROSZCZENIA OSÓB TRZECICH) WYNIKAJĄCE Z UŻYWANIA LUB NIEMOŻNOŚCI UŻYWANIA OPROGRAMOWANIA ALBO Z DECYZJI PODJĘTYCH NA PODSTAWIE JEGO WYNIKÓW, NAWET JEŚLI ZOSTALI POWIADOMIENI O MOŻLIWOŚCI TAKICH SZKÓD I NIEZALEŻNIE OD PODSTAWY ROSZCZENIA (UMOWA, CZYN NIEDOZWOLONY, ODPOWIEDZIALNOŚĆ NA ZASADZIE RYZYKA LUB INNA). Oprogramowanie nie jest certyfikowanym systemem bezpieczeństwa, alarmowym ani nadzoru i nie należy go używać tam, gdzie brak wykrycia lub błędne wykrycie może spowodować szkody na osobie lub mieniu. W krajach, które nie dopuszczają całkowitego wyłączenia, odpowiedzialność jest ograniczona w najszerszym dozwolonym zakresie.

5. DANE I PRYWATNOŚĆ
Oprogramowanie działa lokalnie: nie wysyła nagrań, obrazów, wyników ani innych danych do autora ani do usług zewnętrznych. Jedynym połączeniem sieciowym jest połączenie z kamerą RTSP, którą wskażesz. Fragmenty i raporty są zapisywane w wybranym przez ciebie folderze; ustawienia znajdują się w pliku config.json obok programu, a hasło do kamery jest zaszyfrowane przez ochronę danych systemu Windows dla twojego użytkownika. W odniesieniu do analizowanych obrazów i tworzonych plików administratorem danych jesteś ty.

6. LICENCJE I KOMPONENTY OSÓB TRZECICH
Program jest rozpowszechniany na licencji GNU GPL w wersji 3 z dodatkowymi warunkami wskazanymi w pliku NOTICE; modele rozpoznawania YOLOv8m firmy Ultralytics są rozpowszechniane na licencji GNU AGPL w wersji 3; licencje pozostałych komponentów znajdują się w pliku THIRD_PARTY_LICENSES.md. Masz obowiązek ich przestrzegać. Niniejsze warunki uzupełniają te licencje i nie ograniczają praw do kopiowania, modyfikowania i rozpowszechniania; klauzule 3 i 4 powtarzają i uzupełniają sekcje 15 i 16 licencji GPL v3.

7. ZMIANY, PRAWO WŁAŚCIWE I POSTANOWIENIA KOŃCOWE
Niniejsze warunki mogą zostać zaktualizowane w kolejnych wersjach oprogramowania; przy pierwszym uruchomieniu wersji z nowymi warunkami zostaną przedstawione ponownie. Jeśli którakolwiek klauzula okaże się nieważna, pozostałe pozostają w mocy. Z zastrzeżeniem bezwzględnie obowiązujących przepisów chroniących ciebie, zastosowanie ma prawo włoskie.

Naciskając „Akceptuję”, potwierdzasz, że przeczytałeś i zaakceptowałeś wszystkie powyższe punkty, że używasz MoveSpotter wyłącznie do własnych nagrań, ekranów i kamer albo za zgodą oraz że ponosisz pełną odpowiedzialność za sposób korzystania z programu.
"""

_EL = """\
ΟΡΟΙ ΧΡΗΣΗΣ ΚΑΙ ΑΠΟΚΛΕΙΣΜΟΣ ΕΥΘΥΝΗΣ — MoveSpotter
Έκδοση {v} της {d}

Διαβάστε προσεκτικά. Πατώντας «Αποδέχομαι» δηλώνετε ότι διαβάσατε, κατανοήσατε και αποδεχθήκατε πλήρως τους παρόντες όρους. Αν δεν τους αποδέχεστε, πατήστε «Απορρίπτω»: το πρόγραμμα κλείνει και δεν μπορείτε να το χρησιμοποιήσετε.

1. ΤΙ ΕΙΝΑΙ ΤΟ MOVESPOTTER
Το MoveSpotter είναι ένα πρόγραμμα για Windows που αναλύει εικόνες βίντεο: ένα αρχείο, ό,τι εμφανίζεται στην οθόνη του υπολογιστή (μια ολόκληρη οθόνη ή μια περιοχή) ή τη ροή RTSP μιας κάμερας. Με ένα μοντέλο αυτόματης αναγνώρισης αναζητά τα κινούμενα αντικείμενα που ταιριάζουν με τα επιλεγμένα φίλτρα (είδος, χρώμα, κατεύθυνση, ταχύτητα, ζώνη), αποθηκεύει σύντομα αποσπάσματα βίντεο και γράφει μια αναφορά κειμένου. Η ανάλυση γίνεται στον υπολογιστή σας.

2. ΕΠΙΤΡΕΠΟΜΕΝΗ ΧΡΗΣΗ ΚΑΙ ΕΥΘΥΝΗ ΤΟΥ ΧΡΗΣΤΗ
Μπορείτε να αναλύετε μόνο βίντεο, οθόνες και κάμερες που σας ανήκουν ή για τα οποία έχετε τη ρητή και ισχύουσα άδεια του δικαιούχου. Είστε αποκλειστικά υπεύθυνοι: (α) να ελέγχετε ότι η χρήση που κάνετε είναι νόμιμη στη χώρα σας και στον τόπο της λήψης· (β) να τηρείτε τους κανόνες για τη βιντεοεπιτήρηση, την προστασία των προσωπικών δεδομένων, το απόρρητο, την πνευματική ιδιοκτησία και το εργατικό δίκαιο, και να λαμβάνετε κάθε απαιτούμενη συγκατάθεση, ενημέρωση ή άδεια· (γ) να φυλάσσετε και να χρησιμοποιείτε σωστά τα αποσπάσματα, τις αναφορές και τις αποθηκευμένες ρυθμίσεις, που μπορεί να περιέχουν εικόνες προσώπων, πινακίδες κυκλοφορίας και άλλα προσωπικά δεδομένα. Απαγορεύεται η χρήση του λογισμικού για την παρακολούθηση ή την ταυτοποίηση προσώπων χωρίς νομική βάση, για την πρόσβαση σε κάμερες ή συστήματα χωρίς άδεια, για την παραβίαση δικαιωμάτων τρίτων ή για οποιονδήποτε παράνομο σκοπό. Ο δημιουργός δεν ελέγχει και δεν μπορεί να ελέγξει τη χρήση που κάνετε.

3. ΚΑΜΙΑ ΕΓΓΥΗΣΗ («AS IS»)
ΣΤΟΝ ΜΕΓΙΣΤΟ ΒΑΘΜΟ ΠΟΥ ΕΠΙΤΡΕΠΕΙ ΤΟ ΕΦΑΡΜΟΣΤΕΟ ΔΙΚΑΙΟ, ΤΟ ΠΡΟΓΡΑΜΜΑ ΠΑΡΕΧΕΤΑΙ «ΩΣ ΕΧΕΙ» ΚΑΙ «ΩΣ ΔΙΑΤΙΘΕΤΑΙ», ΧΩΡΙΣ ΚΑΜΙΑ ΕΓΓΥΗΣΗ, ΡΗΤΗ Ή ΣΙΩΠΗΡΗ, ΣΥΜΠΕΡΙΛΑΜΒΑΝΟΜΕΝΩΝ ΕΝΔΕΙΚΤΙΚΑ ΤΩΝ ΣΙΩΠΗΡΩΝ ΕΓΓΥΗΣΕΩΝ ΕΜΠΟΡΕΥΣΙΜΟΤΗΤΑΣ, ΚΑΤΑΛΛΗΛΟΤΗΤΑΣ ΓΙΑ ΣΥΓΚΕΚΡΙΜΕΝΟ ΣΚΟΠΟ, ΜΗ ΠΡΟΣΒΟΛΗΣ ΔΙΚΑΙΩΜΑΤΩΝ ΤΡΙΤΩΝ, ΑΚΡΙΒΕΙΑΣ, ΔΙΑΘΕΣΙΜΟΤΗΤΑΣ ΚΑΙ ΑΠΟΥΣΙΑΣ ΣΦΑΛΜΑΤΩΝ. ΟΛΟΣ Ο ΚΙΝΔΥΝΟΣ ΩΣ ΠΡΟΣ ΤΗΝ ΠΟΙΟΤΗΤΑ ΚΑΙ ΤΙΣ ΕΠΙΔΟΣΕΙΣ ΤΟΥ ΛΟΓΙΣΜΙΚΟΥ ΒΑΡΥΝΕΙ ΕΣΑΣ. Ειδικότερα, η αναγνώριση είναι αυτόματη και στατιστική: δεν παρέχεται εγγύηση ότι θα βρεθούν όλα τα αντικείμενα, ότι όσα επισημαίνονται είναι πραγματικά, ούτε ότι το είδος, το χρώμα, η κατεύθυνση, η ταχύτητα, η ζώνη και οι ώρες που αναφέρονται είναι σωστά. Αντικείμενα μπορεί να διαφύγουν ή να επισημανθούν κατά λάθος. Τα αποτελέσματα δεν αποτελούν απόδειξη και δεν αντικαθιστούν την παρακολούθηση του βίντεο από άνθρωπο.

4. ΑΠΟΚΛΕΙΣΜΟΣ ΕΥΘΥΝΗΣ
ΣΕ ΚΑΜΙΑ ΠΕΡΙΠΤΩΣΗ, ΕΚΤΟΣ ΑΝ ΤΟ ΕΠΙΒΑΛΛΕΙ ΑΝΑΓΚΑΣΤΙΚΑ Ο ΝΟΜΟΣ, Ο ΔΗΜΙΟΥΡΓΟΣ, ΟΙ ΣΥΝΕΡΓΑΤΕΣ Ή ΟΙ ΔΙΑΝΟΜΕΙΣ ΤΟΥ ΛΟΓΙΣΜΙΚΟΥ ΔΕΝ ΕΥΘΥΝΟΝΤΑΙ ΕΝΑΝΤΙ ΥΜΩΝ Ή ΤΡΙΤΩΝ ΓΙΑ ΟΠΟΙΑΔΗΠΟΤΕ ΑΜΕΣΗ, ΕΜΜΕΣΗ, ΤΥΧΑΙΑ, ΕΙΔΙΚΗ, ΠΑΡΑΔΕΙΓΜΑΤΙΚΗ, ΠΟΙΝΙΚΗ Ή ΑΠΟΘΕΤΙΚΗ ΖΗΜΙΑ (ΣΥΜΠΕΡΙΛΑΜΒΑΝΟΜΕΝΩΝ, ΧΩΡΙΣ ΠΕΡΙΟΡΙΣΜΟ, ΑΠΩΛΕΙΑΣ Ή ΑΛΛΟΙΩΣΗΣ ΔΕΔΟΜΕΝΩΝ, ΑΠΩΛΕΙΑΣ ΚΕΡΔΩΝ Ή ΕΥΚΑΙΡΙΩΝ, ΔΙΑΚΟΠΗΣ ΔΡΑΣΤΗΡΙΟΤΗΤΑΣ, ΒΛΑΒΩΝ Ή ΔΥΣΛΕΙΤΟΥΡΓΙΩΝ ΤΟΥ ΥΠΟΛΟΓΙΣΤΗ, ΣΥΜΒΑΝΤΩΝ ΠΟΥ ΔΕΝ ΕΝΤΟΠΙΣΤΗΚΑΝ Ή ΕΝΤΟΠΙΣΤΗΚΑΝ ΚΑΤΑ ΛΑΘΟΣ, ΚΥΡΩΣΕΩΝ, ΑΞΙΩΣΕΩΝ ΤΡΙΤΩΝ) ΠΟΥ ΠΡΟΚΥΠΤΕΙ ΑΠΟ ΤΗ ΧΡΗΣΗ Ή ΤΗΝ ΑΔΥΝΑΜΙΑ ΧΡΗΣΗΣ ΤΟΥ ΛΟΓΙΣΜΙΚΟΥ Ή ΑΠΟ ΑΠΟΦΑΣΕΙΣ ΠΟΥ ΛΗΦΘΗΚΑΝ ΜΕ ΒΑΣΗ ΤΑ ΑΠΟΤΕΛΕΣΜΑΤΑ ΤΟΥ, ΑΚΟΜΗ ΚΑΙ ΑΝ ΕΧΟΥΝ ΕΝΗΜΕΡΩΘΕΙ ΓΙΑ ΤΟ ΕΝΔΕΧΟΜΕΝΟ ΤΕΤΟΙΩΝ ΖΗΜΙΩΝ ΚΑΙ ΑΝΕΞΑΡΤΗΤΩΣ ΤΗΣ ΒΑΣΗΣ ΤΗΣ ΑΞΙΩΣΗΣ (ΣΥΜΒΑΣΗ, ΑΔΙΚΟΠΡΑΞΙΑ, ΑΝΤΙΚΕΙΜΕΝΙΚΗ ΕΥΘΥΝΗ Ή ΑΛΛΟ). Το λογισμικό δεν είναι πιστοποιημένο σύστημα ασφαλείας, συναγερμού ή επιτήρησης και δεν πρέπει να χρησιμοποιείται όπου μια παράλειψη ή ένα λάθος εντοπισμού μπορεί να προκαλέσει ζημιά σε πρόσωπα ή πράγματα. Στις χώρες που δεν επιτρέπουν τον ολικό αποκλεισμό, η ευθύνη περιορίζεται στον μέγιστο επιτρεπόμενο βαθμό.

5. ΔΕΔΟΜΕΝΑ ΚΑΙ ΙΔΙΩΤΙΚΟΤΗΤΑ
Το λογισμικό λειτουργεί τοπικά: δεν στέλνει βίντεο, εικόνες, αποτελέσματα ή άλλα δεδομένα στον δημιουργό ούτε σε εξωτερικές υπηρεσίες. Η μόνη σύνδεση δικτύου είναι αυτή προς την κάμερα RTSP που ορίζετε εσείς. Τα αποσπάσματα και οι αναφορές αποθηκεύονται στον φάκελο που επιλέγετε· οι ρυθμίσεις βρίσκονται στο αρχείο config.json δίπλα στο πρόγραμμα, με τον κωδικό της κάμερας κρυπτογραφημένο από την προστασία δεδομένων των Windows για τον χρήστη σας. Για τις εικόνες που αναλύετε και τα αρχεία που παράγετε, υπεύθυνος επεξεργασίας είστε εσείς.

6. ΑΔΕΙΕΣ ΚΑΙ ΣΤΟΙΧΕΙΑ ΤΡΙΤΩΝ
Το πρόγραμμα διανέμεται με την άδεια GNU GPL έκδοση 3 με τους πρόσθετους όρους που αναφέρονται στο αρχείο NOTICE· τα μοντέλα αναγνώρισης YOLOv8m της Ultralytics διανέμονται με την άδεια GNU AGPL έκδοση 3· οι άδειες των υπόλοιπων στοιχείων βρίσκονται στο THIRD_PARTY_LICENSES.md. Οφείλετε να τις τηρείτε. Οι παρόντες όροι προστίθενται σε αυτές τις άδειες και δεν περιορίζουν τα δικαιώματα αντιγραφής, τροποποίησης και αναδιανομής· οι ρήτρες 3 και 4 αναπαράγουν και συμπληρώνουν τις ενότητες 15 και 16 της GPL v3.

7. ΤΡΟΠΟΠΟΙΗΣΕΙΣ, ΕΦΑΡΜΟΣΤΕΟ ΔΙΚΑΙΟ ΚΑΙ ΤΕΛΙΚΕΣ ΔΙΑΤΑΞΕΙΣ
Οι παρόντες όροι μπορεί να ενημερωθούν σε επόμενες εκδόσεις του λογισμικού· στο πρώτο άνοιγμα μιας έκδοσης με νέους όρους θα σας παρουσιαστούν ξανά. Αν κάποια ρήτρα είναι άκυρη, οι υπόλοιπες παραμένουν σε ισχύ. Με την επιφύλαξη αναγκαστικών κανόνων που σας προστατεύουν, εφαρμόζεται το ιταλικό δίκαιο.

Πατώντας «Αποδέχομαι» επιβεβαιώνετε ότι διαβάσατε και αποδεχθήκατε όλα τα παραπάνω σημεία, ότι χρησιμοποιείτε το MoveSpotter μόνο σε δικά σας βίντεο, οθόνες και κάμερες ή με άδεια, και ότι αναλαμβάνετε κάθε ευθύνη για τη χρήση που κάνετε.
"""

_SQ = """\
KUSHTET E PËRDORIMIT DHE PËRJASHTIMI I PËRGJEGJËSISË — MoveSpotter
Versioni {v} i datës {d}

Lexoni me kujdes. Duke shtypur "Pranoj" deklaroni se i keni lexuar, kuptuar dhe pranuar plotësisht këto kushte. Nëse nuk i pranoni, shtypni "Refuzoj": programi mbyllet dhe nuk mund ta përdorni.

1. ÇFARË ËSHTË MOVESPOTTER
MoveSpotter është një program për Windows që analizon pamje video: një skedar, atë që shfaqet në ekranin e kompjuterit (një monitor i tërë ose një zonë) ose transmetimin RTSP të një kamere. Me një model njohjeje automatike kërkon objektet në lëvizje që përputhen me filtrat e zgjedhur (lloji, ngjyra, drejtimi, shpejtësia, zona), ruan pjesë të shkurtra videoje dhe shkruan një raport me tekst. Analiza bëhet në kompjuterin tuaj.

2. PËRDORIMI I LEJUAR DHE PËRGJEGJËSIA E PËRDORUESIT
Mund të analizoni vetëm video, ekrane dhe kamera që ju përkasin ose për të cilat keni autorizimin e shprehur dhe të vlefshëm të atij që ka të drejtë ta japë. Jeni i vetmi përgjegjës për: (a) të verifikuar që përdorimi juaj është i ligjshëm në vendin tuaj dhe në vendin e xhirimit; (b) të respektuar rregullat për vëzhgimin me kamera, mbrojtjen e të dhënave personale, konfidencialitetin, të drejtën e autorit dhe të drejtën e punës, dhe për të marrë çdo pëlqim, njoftim ose autorizim të kërkuar; (c) të ruajtur dhe përdorur si duhet pjesët e videos, raportet dhe cilësimet e ruajtura, që mund të përmbajnë pamje personash, targa dhe të dhëna të tjera personale. Ndalohet përdorimi i programit për të vëzhguar ose identifikuar persona pa bazë ligjore, për të hyrë në kamera ose sisteme pa autorizim, për të shkelur të drejtat e të tjerëve ose për çdo qëllim të paligjshëm. Autori nuk e kontrollon dhe nuk mund ta kontrollojë përdorimin që i bëni.

3. ASNJË GARANCI ("AS IS")
NË MASËN MAKSIMALE TË LEJUAR NGA LIGJI I ZBATUESHËM, PROGRAMI OFROHET "SIÇ ËSHTË" DHE "SIÇ ËSHTË I DISPONUESHËM", PA ASNJË LLOJ GARANCIE, TË SHPREHUR OSE TË NËNKUPTUAR, PËRFSHIRË, POR PA U KUFIZUAR NË, GARANCITË E NËNKUPTUARA TË TREGTUESHMËRISË, PËRSHTATSHMËRISË PËR NJË QËLLIM TË CAKTUAR, MOSSHKELJES SË TË DREJTAVE TË TË TRETËVE, SAKTËSISË, DISPONUESHMËRISË DHE MUNGESËS SË GABIMEVE. I GJITHË RREZIKU LIDHUR ME CILËSINË DHE PERFORMANCËN E PROGRAMIT ËSHTË I JUAJI. Në veçanti, njohja është automatike dhe statistikore: nuk garantohet që të gjenden të gjitha objektet, që ato të sinjalizuara të jenë reale, as që lloji, ngjyra, drejtimi, shpejtësia, zona dhe kohët e treguara të jenë të sakta. Objektet mund të mos kapen dhe mund të sinjalizohen gabimisht. Rezultatet nuk janë provë dhe nuk e zëvendësojnë shikimin e videos nga një person.

4. PËRJASHTIMI I PËRGJEGJËSISË
NË ASNJË RAST, PËRVEÇ SA KËRKOHET DETYRIMISHT NGA LIGJI, AUTORI, BASHKËPUNËTORËT OSE SHPËRNDARËSIT E PROGRAMIT NUK MBAJNË PËRGJEGJËSI NDAJ JUSH OSE NDAJ TË TRETËVE PËR ASNJË DËM TË DREJTPËRDREJTË, TË TËRTHORTË, TË RASTËSISHËM, TË VEÇANTË, SHEMBULLOR, NDËSHKIMOR OSE PASUES (PËRFSHIRË, PA KUFIZIM, HUMBJEN OSE DËMTIMIN E TË DHËNAVE, HUMBJEN E FITIMEVE OSE TË MUNDËSIVE, NDËRPRERJEN E VEPRIMTARISË, DEFEKTET OSE KEQFUNKSIONIMET E KOMPJUTERIT, NGJARJET E PAZBULUARA OSE TË ZBULUARA GABIMISHT, SANKSIONET, PRETENDIMET E TË TRETËVE) QË RRJEDH NGA PËRDORIMI OSE PAMUNDËSIA E PËRDORIMIT TË PROGRAMIT OSE NGA VENDIMET E MARRA MBI BAZËN E REZULTATEVE TË TIJ, EDHE NËSE JANË NJOFTUAR PËR MUNDËSINË E DËMEVE TË TILLA DHE CILADO QOFTË BAZA E PRETENDIMIT (KONTRATË, DËM JASHTËKONTRAKTOR, PËRGJEGJËSI OBJEKTIVE OSE TJETËR). Programi nuk është sistem i certifikuar sigurie, alarmi ose vëzhgimi dhe nuk duhet përdorur aty ku një moszbulim ose një zbulim i gabuar mund t'u shkaktojë dëm personave ose sendeve. Në vendet që nuk e lejojnë përjashtimin e plotë, përgjegjësia kufizohet në masën maksimale të lejuar.

5. TË DHËNAT DHE PRIVATËSIA
Programi punon në kompjuterin tuaj: nuk dërgon video, pamje, rezultate ose të dhëna të tjera tek autori apo te shërbime të jashtme. E vetmja lidhje në rrjet është ajo me kamerën RTSP që tregoni ju. Pjesët e videos dhe raportet ruhen në dosjen që zgjidhni; cilësimet janë në skedarin config.json pranë programit, me fjalëkalimin e kamerës të shifruar nga mbrojtja e të dhënave të Windows për përdoruesin tuaj. Për pamjet që analizoni dhe skedarët që krijoni, kontrolluesi i të dhënave jeni ju.

6. LICENCAT DHE PËRBËRËSIT E TË TRETËVE
Programi shpërndahet me licencën GNU GPL versioni 3 me kushtet shtesë të treguara në skedarin NOTICE; modelet e njohjes YOLOv8m të Ultralytics shpërndahen me licencën GNU AGPL versioni 3; licencat e përbërësve të tjerë janë në THIRD_PARTY_LICENSES.md. Jeni i detyruar t'i respektoni. Këto kushte u shtohen atyre licencave dhe nuk i kufizojnë të drejtat e kopjimit, ndryshimit dhe rishpërndarjes; klauzolat 3 dhe 4 riprodhojnë dhe plotësojnë seksionet 15 dhe 16 të GPL v3.

7. NDRYSHIMET, LIGJI I ZBATUESHËM DHE DISPOZITAT PËRFUNDIMTARE
Këto kushte mund të përditësohen në versionet e ardhshme të programit; në hapjen e parë të një versioni me kushte të reja do t'ju paraqiten përsëri. Nëse një klauzolë është e pavlefshme, të tjerat mbeten në fuqi. Me përjashtim të rregullave të detyrueshme që ju mbrojnë, zbatohet ligji italian.

Duke shtypur "Pranoj" konfirmoni se i keni lexuar dhe pranuar të gjitha pikat e mësipërme, se e përdorni MoveSpotter vetëm me video, ekrane dhe kamera tuajat ose me autorizim, dhe se merrni përsipër çdo përgjegjësi për përdorimin që i bëni.
"""

TEXTS = {"it": _IT, "en": _EN, "de": _DE, "fr": _FR, "es": _ES, "nl": _NL, "pl": _PL, "el": _EL, "sq": _SQ}

# etichette dei pulsanti, nella lingua dei termini (non passano da tr: devono seguire la lingua scelta nella finestra)
LABELS = {
    "it": ("Termini d'uso", "Accetto", "Rifiuto", "Scegli la lingua", "Leggi i termini fino in fondo: con Rifiuto il programma si chiude."),
    "en": ("Terms of use", "I accept", "I decline", "Choose your language", "Read the terms to the end: with Decline the program closes."),
    "de": ("Nutzungsbedingungen", "Ich akzeptiere", "Ich lehne ab", "Sprache wählen", "Lesen Sie die Bedingungen bis zum Ende: mit Ablehnen wird das Programm beendet."),
    "fr": ("Conditions d'utilisation", "J'accepte", "Je refuse", "Choisissez la langue", "Lisez les conditions jusqu'au bout : avec Refuser, le programme se ferme."),
    "es": ("Términos de uso", "Acepto", "Rechazo", "Elija el idioma", "Lea los términos hasta el final: con Rechazo el programa se cierra."),
    "nl": ("Gebruiksvoorwaarden", "Ik accepteer", "Ik weiger", "Kies uw taal", "Lees de voorwaarden tot het einde: met Weigeren sluit het programma af."),
    "pl": ("Warunki użytkowania", "Akceptuję", "Odrzucam", "Wybierz język", "Przeczytaj warunki do końca: po Odrzucam program się zamknie."),
    "el": ("Όροι χρήσης", "Αποδέχομαι", "Απορρίπτω", "Επιλέξτε γλώσσα", "Διαβάστε τους όρους μέχρι το τέλος: με Απορρίπτω το πρόγραμμα κλείνει."),
    "sq": ("Kushtet e përdorimit", "Pranoj", "Refuzoj", "Zgjidhni gjuhën", "Lexoni kushtet deri në fund: me Refuzoj programi mbyllet."),
}


def text(lang: str) -> str:
    """Il testo completo dei termini nella lingua (italiano se la lingua non c'e')."""
    return TEXTS.get(lang, _IT).format(v=TERMS_VERSION, d=TERMS_DATE)


def labels(lang: str) -> tuple[str, str, str, str, str]:
    """(titolo, Accetto, Rifiuto, Scegli la lingua, nota) nella lingua."""
    return LABELS.get(lang, LABELS["it"])


def markdown() -> str:
    """TERMS.md: tutte le lingue, una sezione per lingua."""
    from .i18n import LANGUAGES

    out = ["# MoveSpotter — Terms of use / Termini d'uso", "",
           f"Version {TERMS_VERSION} ({TERMS_DATE}). Generated from `movespotter/terms.py` "
           "(`python -m movespotter.terms > TERMS.md`). The program asks for the language on first launch, "
           "then shows these terms in the chosen language and keeps the acceptance (version and date) in "
           "`config.json`; they are shown again when the version changes.", ""]
    for code in ("it", "en", "de", "fr", "es", "nl", "pl", "el", "sq"):
        out += [f"## {LANGUAGES[code]} ({code})", "", "```text", text(code).rstrip(), "```", ""]
    return "\n".join(out)


if __name__ == "__main__":
    import sys

    sys.stdout.buffer.write(markdown().encode("utf-8"))
