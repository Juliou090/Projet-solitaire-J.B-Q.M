# Architecture du projet Solitaire

Règle du cahier des charges : **la logique du jeu est séparée de l'affichage**.
Tout ce qui est dans `solitaire/` fonctionne et se teste **sans Tkinter**. Seul `interface/` importe Tkinter.

Légende : ✅ fait · 🟨 commencé (à compléter) · ⬜ à faire

## État actuel

Le jeu est **jouable du début à la fin** (`py main.py`) :
- menu (Jouer / Paramètres / Quitter, et un petit bouton « Règles ») et paramètres (minuteur, parties faisables, cartes piochées 3 ou 1, 6 dos de cartes au choix) ;
- on prend une carte ou une suite de cartes à la souris, elle suit la souris, et on la pose sur une colonne ou une fondation ;
- on peut aussi redescendre la carte du dessus d'une fondation dans une colonne ;
- clic sur la pioche = piocher 3 cartes (ou retourner le talon) ; double-clic sur une carte = l'envoyer en fondation ;
- bouton « Annuler » (Pile de coups), bouton « ? » qui affiche les règles pendant la partie, minuteur, nombre de coups, écran de victoire ;
- bouton « Indice » qui propose un coup possible avec le solveur, et fin automatique quand toutes les cartes sont visibles ;
- un double-clic sur la pioche ne pioche qu'une fois, une carte lâchée hors du plateau revient à sa place, et un message prévient si aucune partie faisable n'est trouvée ;
- les erreurs (coup interdit, carte cachée...) s'affichent en rouge en bas de l'écran.

Les mots qu'on n'a pas vus en cours sont expliqués dans **DICTIONNAIRE.md** (numéros `[D1]`, `[D2]`... dans les commentaires).

## Arborescence

```
Projet-solitaire-J.B-Q.M/
├── README.md                ✅ présentation du projet
├── ARCHITECTURE.md          ✅ ce fichier
├── DICTIONNAIRE.md          ✅ explication de ce qu'on n'a pas vu en cours
├── CDC_Solitaire.pdf        ✅ cahier des charges
├── .gitignore               ✅
├── main.py                  ✅ lance le jeu
├── testeur.py               ✅ tests sans fenêtre (py testeur.py)
│
├── solitaire/               # LOGIQUE (aucun Tkinter)
│   ├── __init__.py          ✅
│   ├── exceptions.py        ✅ toutes les exceptions
│   ├── structures.py        ✅ classes Pile et File du cours
│   ├── carte.py             ✅ classe Carte
│   ├── outils.py            ✅ fonctions sur les Files (copie, dernier, couper...)
│   ├── paquet.py            ✅ classe Paquet (52 cartes + mélange)
│   ├── plateau.py           ✅ classes Colonne et Plateau (distribution)
│   ├── regles.py            ✅ vérification des déplacements
│   ├── coups.py             ✅ classe Coup (mémorise un coup pour l'annuler)
│   ├── partie.py            ✅ classe Partie (ce que l'interface appelle)
│   └── experimental.py      🟨 solveur : la partie est-elle faisable ? (expérimental)
│
├── interface/               # AFFICHAGE (Tkinter)
│   ├── parametres.py        ✅ tailles, positions, couleurs, polices, chemins des images
│   ├── composants.py        ✅ Bouton, Ecran, rectangle arrondi, texte avec ombre
│   ├── fenetre.py           ✅ fenêtre, images, options, passage d'un écran à l'autre
│   ├── menu.py              ✅ écran d'accueil + écran des paramètres
│   └── ecran_jeu.py         ✅ plateau, souris (glisser-déposer), messages, minuteur, victoire
│
└── images/
    ├── cartes/              ✅ 52 faces + 6 dos : dos.png, dos_bleu, dos_noir, dos_violet, dos_classique, dos_cuivre (PNG 130x181)
    └── fond_plateau.png     ✅ fond vert (1280x720)
```

## Ce que contient chaque fichier

### Racine

| Fichier | Contenu |
|---|---|
| `main.py` | Une fonction `main()` qui crée la fenêtre Tkinter, la `Fenetre`, et lance `mainloop()`. Aucune variable globale. |
| `testeur.py` | Tests avec `assert`, un groupe de tests par fonction (`tester_pile`, `tester_regles`, `tester_actions`, `tester_experimental`...). Lancement : `py testeur.py`. Ajout de tests pour les outils de File, la victoire, la fin automatique, un déplacement refusé et plusieurs annulations. |

### `solitaire/` : la logique

| Fichier | Qui | Contenu |
|---|---|---|
| `exceptions.py` | Quentin + Julien | `SolitaireError` (mère de toutes), `PileVideError`, `FileVideError`, `MouvementInvalideError`, `CarteCacheeError`, `CarteInvalideError`, `PiocheVideError`, `AnnulationImpossibleError`. |
| `structures.py` | Quentin + Julien | `Pile` (`est_vide`, `sommet`, `taille`, `empiler`, `depiler`) et `File` (`est_vide`, `tete`, `taille`, `enfiler`, `defiler`). **Seulement les méthodes du cours**, liste interne privée. |
| `carte.py` | Quentin + Julien | `Carte(valeur, couleur)` : état visible **privé** changé seulement par `retourner()`. `est_visible()`, `est_rouge()`, `nom()`, `nom_image()`. |
| `outils.py` | Julien + Quentin | `copie_file`, `dernier`, `retirer_dernier`, `couper`, `vider_dans` : nécessaires car une File ne donne accès qu'à sa tête. |
| `paquet.py` | Julien | `Paquet` : crée les 52 cartes, `melanger()` les renvoie dans une **Pile** (mélange en faisant tourner une File, sans liste). |
| `plateau.py` | Julien + Quentin | `Colonne` (Pile `cachees` + File `visibles`, `retourner_cachee()`) et `Plateau` (pioche, talon, fondations, colonnes, `distribuer()`). |
| `regles.py` | Quentin | `verifier_pose_colonne`, `verifier_suite`, `verifier_deplacement_colonne`, `verifier_fondation` : lèvent `MouvementInvalideError` ou `CarteCacheeError`. |
| `coups.py` | Quentin | `Coup` : retient un coup (piocher, recycler, déplacer) pour pouvoir l'annuler. |
| `partie.py` | Julien + Quentin | `Partie(graine, nb_pioche)` (3 cartes par défaut, 1 en mode facile) : `piocher()`, `recycler_talon()`, `deplacer()` (depuis une colonne, le talon ou une fondation), `envoyer_en_fondation()`, `annuler()` (**Pile de coups**), `est_gagnee()`. Ajout de `toutes_cartes_visibles()` et `fin_automatique()` pour envoyer les cartes possibles aux fondations quand toutes sont visibles. |
| `experimental.py` | Julien | `Solveur` et `est_faisable(graine)` : cherche une suite de coups gagnante en jouant puis en annulant (retour sur trace). S'arrête après 4000 positions. Le solveur essaie aussi les retours fondation → colonne, et `coup_conseille(partie)` renvoie un coup possible pour le bouton Indice. |

### `interface/` : l'affichage

| Fichier | Contenu |
|---|---|
| `parametres.py` | Constantes : taille de la fenêtre et des cartes, positions, décalages, couleurs, polices, chemins des images, liste des dos (`DOS_CARTES`), texte des règles (`TEXTE_REGLES`). |
| `composants.py` | `rectangle_arrondi()`, `texte_ombre()`, `panneau_regles()` (utilisé dans le menu et dans le jeu), classe `Bouton` (dessiné sur le Canvas), classe `Ecran` (Canvas + fond vert, dont héritent les écrans). |
| `fenetre.py` | `Fenetre` : charge les images, garde les options (`self.options`), change d'écran, choisit la graine de la partie (faisable si l'option est activée). La recherche d'une partie faisable affiche sa progression et prévient si aucun essai n'aboutit. |
| `menu.py` | `EcranMenu` (accueil), `EcranRegles` et `EcranParametres` (une ligne Oui/Non par option, et le choix du dos avec deux flèches). |
| `ecran_jeu.py` | `EcranJeu` : dessin du plateau, zones de la souris (`dans_rectangle`, `trouver_carte`, `trouver_destination`), glisser-déposer (`appuyer`, `glisser`, `relacher`), double-clic, `jouer()` qui attrape `SolitaireError` et affiche le message, Annuler, minuteur, victoire. Ajout du bouton Indice (`demander_indice`), de la fin automatique après un coup réussi (sauf après Annuler), et du dépôt limité à la zone du plateau. |

## Qui utilise quoi

```
main.py ──> interface/fenetre.py ──> menu.py, ecran_jeu.py ──> composants.py, parametres.py
                     │                         │
                     └──> images/              └──> solitaire/partie.py ──> plateau, paquet, regles, coups
                                                                     │
                                                                     └──> carte, structures, outils, exceptions
            interface/fenetre.py ──> solitaire/experimental.py ──> partie.py
```

Pour le bouton Indice, `interface/ecran_jeu.py` appelle aussi `coup_conseille` dans `solitaire/experimental.py`.

`solitaire/` n'importe jamais `interface/`.

## Rappels du cahier des charges

- Toute zone de cartes **cachées** (pioche, cartes cachées d'une colonne) est une **Pile**.
- Toute zone de cartes **visibles** (talon, cartes visibles d'une colonne, fondations) est une **File**.
- Une carte est un **objet**, jamais un tuple, une liste ou un dictionnaire.
- Aucune liste Python pour remplacer une pile ou une file de cartes.
- Aucune variable globale.
- Les exceptions sont attrapées dans l'interface et affichées au joueur, sans planter.
