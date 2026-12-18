# MoveSpotter — Manuel d'utilisation

MoveSpotter cherche dans une vidéo, sur le bureau ou dans le flux d'une caméra les **objets en mouvement qui correspondent aux filtres** que vous choisissez : type d'objet, couleur, direction, vitesse et zone de l'image. Pour chaque objet trouvé, il enregistre un court extrait vidéo, avec quelques secondes avant et après, et écrit à la fin un rapport texte.

Ce manuel décrit la version compilée, `MoveSpotter.exe`. Les numéros orange sur les images correspondent aux listes numérotées du texte.

## Sommaire

- [1. Avant de commencer](#1-avant-de-commencer)
- [2. La fenêtre principale](#2-la-fenêtre-principale)
- [3. Choisir la source](#3-choisir-la-source)
- [4. Tracer la zone du bureau](#4-tracer-la-zone-du-bureau)
- [5. Paramètres communs](#5-paramètres-communs)
- [6. Filtres](#6-filtres)
- [7. Lancer l'analyse](#7-lancer-lanalyse)
- [8. Les résultats](#8-les-résultats)
- [9. Langue et manuel](#9-langue-et-manuel)
- [10. Raccourcis clavier](#10-raccourcis-clavier)
- [11. Problèmes fréquents](#11-problèmes-fréquents)
- [12. Licences et crédits](#12-licences-et-crédits)

---

## 1. Avant de commencer

Il vous faut un PC sous Windows 10 ou 11 en 64 bits. MoveSpotter ne s'installe pas : c'est un seul fichier, `MoveSpotter.exe`, à garder dans un dossier avec le dossier `models`.

```
MoveSpotter\
    MoveSpotter.exe
    models\
        yolov8m_320.onnx
        yolov8m_480.onnx
        yolov8m_640.onnx
```

- **Le dossier `models` doit rester à côté de l'exe.** Il contient les trois modèles qui reconnaissent les objets. S'il manque, l'erreur **Modèle manquant** apparaît au lancement de l'analyse.
- **Carte graphique.** Le programme utilise la carte graphique de n'importe quelle marque (NVIDIA, AMD, Intel, même intégrée) à travers DirectX 12. Sans carte adaptée, il utilise le processeur : cela fonctionne quand même, mais plus lentement.
- **Réglages.** Les choix faits dans la fenêtre sont enregistrés dans le fichier `config.json` à côté de l'exe et retrouvés à l'ouverture suivante.
- **Aucune donnée ne quitte le PC.** Toute l'analyse se fait sur votre ordinateur.

**Au premier lancement**, le programme demande deux choses avant de s'ouvrir.

![Choix de la langue](00-language.png)

1. **La langue.** Appuyez sur celle que vous préférez : vous pourrez la changer ensuite depuis la fenêtre principale.

![Conditions d'utilisation](00-terms.png)

2. **Les conditions d'utilisation**, dans la langue choisie : elles décrivent l'utilisation autorisée et expliquent que le programme est fourni « en l'état », sans garantie et sans responsabilité de l'auteur. Faites défiler le texte jusqu'au bout.
3. **Je refuse** ferme le programme.
4. **J'accepte** ne s'active qu'après avoir fait défiler le texte jusqu'au bout : appuyez dessus pour ouvrir le programme.

Le choix est mémorisé : les fois suivantes, le programme s'ouvre directement. Les conditions ne sont présentées à nouveau que si elles changent avec une nouvelle version. Le texte complet se trouve aussi dans le fichier `TERMS.md`.

## 2. La fenêtre principale

![La fenêtre principale](01-main.png)

1. **Onglets des sources.** Choisissez d'où vient la vidéo : Fichier vidéo, Bureau (direct), Bureau (zone) ou Flux RTSP.
2. **Réglages de la source.** Ils changent selon l'onglet choisi. Voir [Choisir la source](#3-choisir-la-source).
3. **Paramètres communs.** Dossier de sortie, durée des extraits, modèle et précision : ils valent pour toutes les sources. Voir [Paramètres communs](#5-paramètres-communs).
4. **Filtres.** Ils décrivent l'objet que vous cherchez. Voir [Filtres](#6-filtres).
5. **Démarrer** et **Arrêter** lancent et arrêtent l'analyse.
6. **Vidéo.** Pendant l'analyse, la vidéo défile ici, avec un viseur rouge sur les objets trouvés.
7. **Ligne d'état.** Progression, compteurs et boutons pour ouvrir les résultats.
8. **Manuel** ouvre ce manuel. Le menu à côté change la **langue** du programme.

En dessous, le pied de la fenêtre affiche le dernier message, le modèle utilisé et les raccourcis clavier.

## 3. Choisir la source

![Les quatre sources](02-sources.png)

1. **Fichier vidéo.** Saisissez le chemin de la vidéo ou choisissez-la avec le bouton à droite du champ. Les formats les plus courants sont acceptés : MP4, AVI, MOV, MKV, WEBM. La vidéo est analysée du début à la fin, plus vite que sa durée réelle si l'ordinateur le permet.
2. **Bureau (direct).** Le programme regarde en direct un écran entier. Dans **Écran**, choisissez lequel : `0` signifie tous les écrans ensemble. **Images par seconde** indique combien d'images par seconde capturer : 15 conviennent presque toujours.
3. **Bureau (zone).** Comme la précédente, mais elle ne regarde qu'un rectangle de l'écran, par exemple la fenêtre d'un lecteur vidéo ou d'un logiciel de vidéosurveillance. Le rectangle se trace avec **Configurer** : voir [Tracer la zone du bureau](#4-tracer-la-zone-du-bureau).
4. **Flux RTSP.** Le programme se connecte à une caméra IP ou à un enregistreur vidéo réseau. Remplissez :
   - **Identifiant** et **Mot de passe** : les identifiants de la caméra. Laissez-les vides s'ils ne sont pas nécessaires.
   - **Hôte** : l'adresse de la caméra, par exemple `192.168.1.64`.
   - **Port** : en général `554`.
   - **Chemin du flux** : le chemin du flux, qui dépend de la marque. Il se trouve dans le manuel de la caméra. Exemple : `Streaming/Channels/101`.

Si vous avez déjà l'adresse complète, du type `rtsp://192.168.1.64:554/Streaming/Channels/101`, vous pouvez la coller telle quelle dans le champ **Hôte** : le port et le chemin du flux en sont extraits.

Le mot de passe est enregistré chiffré avec la protection des données de Windows : seul votre utilisateur sur ce PC peut le lire. Il n'apparaît jamais dans le journal ni dans le rapport.

Si la connexion tombe, le programme réessaie tout seul jusqu'à cinq fois. S'il n'y parvient pas, il termine l'analyse et écrit quand même le rapport.

## 4. Tracer la zone du bureau

Dans l'onglet **Bureau (zone)**, appuyez sur **Configurer**. La fenêtre de MoveSpotter se masque et un voile sombre recouvre tout l'écran.

![Tracer la zone](03-area.png)

1. **Le texte en haut** rappelle quoi faire. Il disparaît dès que vous commencez à faire glisser.
2. **Le rectangle.** Maintenez le bouton gauche de la souris sur un coin de la zone et faites glisser jusqu'au coin opposé.
3. **La taille** en pixels de la zone que vous tracez.
4. **Les lignes guides** suivent le pointeur et aident à s'aligner. Quand vous relâchez le bouton, la zone est choisie et la fenêtre de MoveSpotter revient.

Pour annuler, appuyez sur **Échap** ou sur le bouton droit de la souris. Un rectangle trop petit est ignoré : il suffit de le tracer à nouveau.

La zone choisie apparaît dans le champ **Zone à capturer** et reste enregistrée. Pour la changer, appuyez de nouveau sur **Configurer** : la zone précédente reste dessinée comme repère.

## 5. Paramètres communs

Ils se trouvent sous les onglets et valent pour n'importe quelle source.

| Champ | À quoi il sert |
| --- | --- |
| **Dossier de sortie** | Où sont enregistrés les extraits et le rapport. |
| **Sec. avant** | Combien de secondes de vidéo garder avant le moment où l'objet est trouvé. |
| **Sec. après** | Combien de secondes garder après que l'objet n'est plus visible. |
| **Modèle** | Le modèle qui reconnaît les objets. **640 (le plus précis)** voit mieux les objets petits et lointains ; **320 (le plus rapide)** est le plus rapide ; **480 (équilibré)** est entre les deux. |
| **Exécution** | **Auto** utilise la carte graphique s'il y en a une, sinon le processeur. Avec **CPU** ou **GPU (DirectML)**, c'est vous qui choisissez. |
| **Preset** | Règle ensemble les deux champs suivants. **Rapide** : une image sur trois, seuil élevé. **Équilibré** : toutes les images, seuil moyen. **Précis** : seuil bas, trouve davantage mais peut se tromper davantage. **Personnalisé** : débloque les deux curseurs. |
| **Images analysées** | Combien d'images regarder : toutes, ou une sur deux, trois, quatre ou cinq. En sauter rend l'analyse plus rapide. |
| **Confiance minimale** | À quel point le programme doit être sûr avant de prendre un objet en compte. Une valeur basse trouve davantage, une valeur haute se trompe moins. |

## 6. Filtres

Les filtres décrivent l'objet qui vous intéresse. Un objet n'est signalé que s'il respecte **tous** les filtres réglés. Un filtre laissé sur **indifférent** n'est pas appliqué.

| Filtre | Choix |
| --- | --- |
| **Objet** | personne, voiture, moto, vélo, camion / fourgon, bus, chien, chat. |
| **Couleur** | blanc, noir, rouge, bleu, vert, jaune, orange, gris, argent. |
| **Direction** | gauche → droite, droite → gauche, haut → bas, bas → haut. |
| **Vitesse** | lentement, à vitesse modérée, rapidement. |
| **Zone** | gauche, centre, droite : le tiers de l'image où se trouve l'objet. |

Le bouton avec le **×** à droite des filtres les remet tous sur **indifférent**.

Quelques points à connaître :

- La **couleur** est la couleur dominante de l'objet, mesurée sur plusieurs images. Avec peu de lumière, des reflets ou à contre-jour, elle peut être imprécise : si un objet n'est pas trouvé, essayez de retirer le filtre de couleur.
- La **vitesse** est estimée d'après le déplacement de l'objet dans l'image, et non en kilomètres par heure : elle dépend donc de la distance et du cadrage.
- Un objet n'est évalué que lorsqu'il est **entièrement entré dans l'image**. Tant qu'il entre encore par le bord, le programme attend, car une camionnette vue à moitié peut ressembler à une voiture.

## 7. Lancer l'analyse

Appuyez sur **Démarrer** ou sur la touche **F5**. Après quelques secondes, le temps de charger le modèle, la vidéo commence à défiler.

![Analyse en cours](04-analysis.png)

1. **Le viseur rouge** marque chaque objet qui respecte les filtres et le suit dans son mouvement.
2. **L'avis** apparaît un instant à chaque nouvel objet trouvé, avec un signal sonore.
3. **L'heure** dans la vidéo : la position dans le fichier, ou le temps écoulé depuis le lancement si la source est en direct.
4. **La progression.** Avec les sources en direct, la barre défile en continu et `LIVE` apparaît à côté.
5. **Les compteurs** : position, images analysées, vitesse d'analyse, objets trouvés et extraits enregistrés.
6. **Arrêter** (ou la touche **Échap**) arrête l'analyse. Les extraits déjà enregistrés restent et le rapport est écrit quand même.

Avec un fichier, l'analyse se termine toute seule à la fin de la vidéo. Avec le bureau et le flux, elle continue jusqu'à ce que vous appuyiez sur **Arrêter**.

Pendant l'analyse, on ne peut changer ni la source ni la langue. Si vous fermez la fenêtre pendant l'analyse, le programme l'arrête, écrit le rapport puis se ferme.

## 8. Les résultats

![Les résultats](05-results.png)

1. **Correspondances** : la liste des objets trouvés, avec heure, type, couleur, vitesse et zone.
2. **Journal** : ce que le programme a fait, avec les erreurs éventuelles.
3. **Dossier** ouvre le dossier contenant les extraits.
4. **Rapport** ouvre le rapport texte.
5. **Détails** (ou la touche **F6**) affiche et masque le panneau avec la liste et le journal. Si l'analyse échoue, il s'ouvre tout seul.

Dans le dossier de sortie, vous trouvez :

| Fichier | Contenu |
| --- | --- |
| `nom_match_001.mp4`, `nom_match_002.mp4`… | Un extrait pour chaque passage, avec le viseur dessiné sur les objets. Si deux objets passent à peu de temps d'intervalle, ils se retrouvent dans le même extrait. |
| `nom_match_report.txt` | Le rapport : source, modèle, filtres utilisés et liste des objets trouvés avec l'heure. |

`nom` est le nom de la vidéo analysée. Pour les sources en direct, c'est `desktop_`, `area_` ou `rtsp_` suivi de la date et de l'heure du lancement, de sorte que chaque analyse a ses propres fichiers.

## 9. Langue et manuel

Le menu en haut à droite, à côté de **Manuel**, change la langue : italiano, English, Deutsch, Français, Español, Nederlands, Polski, Ελληνικά et Shqip. La langue se choisit au premier lancement et peut être changée ici à tout moment. Le rapport et le journal sont écrits dans la langue choisie.

**Manuel** (ou la touche **F1**) ouvre ce manuel dans la langue du programme. Dans la fenêtre du manuel, le sommaire à gauche mène aux chapitres, **Ctrl+F** cherche dans le texte et un clic sur une image l'ouvre en taille réelle.

## 10. Raccourcis clavier

| Touche | Action |
| --- | --- |
| **F1** | Ouvre le manuel. |
| **F5** | Lance l'analyse. |
| **Échap** | Arrête l'analyse. |
| **F6** | Affiche ou masque Détails. |

## 11. Problèmes fréquents

**« Modèle manquant » apparaît.** Le dossier `models` n'est pas à côté de `MoveSpotter.exe`, ou l'un des trois fichiers manque. Remettez-le à sa place.

**L'analyse est lente.** Choisissez un modèle plus petit, le preset **Rapide**, ou augmentez le pas dans **Images analysées**. Après le lancement, vérifiez dans le pied de la fenêtre si l'exécution se fait sur `Dml` (carte graphique) ou `CPU` (processeur).

**Un objet n'est pas trouvé.** Retirez un filtre à la fois, en commençant par la couleur, pour voir lequel l'exclut. Essayez le preset **Précis** et le modèle **640 (le plus précis)**. Les objets très petits, lointains ou en partie cachés peuvent échapper à la détection.

**Des objets sans rapport sont signalés.** Augmentez la **Confiance minimale** ou ajoutez un filtre.

**Le flux RTSP ne s'ouvre pas.** Vérifiez l'adresse, le port, le chemin du flux et les identifiants. Assurez-vous que la caméra est joignable depuis le réseau du PC et que la même adresse s'ouvre dans un lecteur comme VLC.

**Rien n'est trouvé avec le bureau.** Vérifiez que vous avez choisi le bon écran ou la bonne zone : ce que vous voulez analyser doit apparaître dans le panneau vidéo.

**Les extraits en direct vont trop vite ou trop lentement.** Cela arrive quand l'ordinateur ne parvient pas à analyser toutes les images demandées. Baissez **Images par seconde** ou choisissez un modèle plus petit.

## 12. Licences et crédits

MoveSpotter est un logiciel libre, distribué sous la licence GNU GPL version 3 avec des conditions supplémentaires : l'attribution à l'auteur doit être conservée et les versions modifiées doivent utiliser un autre nom et un autre logo. Les modèles du dossier `models` sont des YOLOv8m d'Ultralytics et ont une licence différente, la GNU AGPL version 3. Les détails se trouvent dans les fichiers `LICENSE`, `NOTICE`, `THIRD_PARTY_LICENSES.md` et `models/NOTICE.md` distribués avec le programme.

Auteur : Andrea Cumini — andrea@osintinfo.net — <https://www.osintinfo.net>
