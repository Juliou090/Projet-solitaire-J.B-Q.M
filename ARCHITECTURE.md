# Architecture du projet Solitaire

Règle du cahier des charges : **la logique du jeu est séparée de l'affichage**.
Tout ce qui est dans `solitaire/` fonctionne et se teste **sans Tkinter**. Seul `interface/` importe Tkinter.

Légende : ✅ fait · ⬜ à faire

## Arborescence

```
Projet-solitaire-J.B-Q.M/
├── README.md                ✅ présentation du projet
├── ARCHITECTURE.md          ✅ ce fichier
├── .gitignore               ✅
├── main.py                  ⬜ lance le jeu
├── testeur.py               ✅ tests sans fenêtre (à compléter au fur et à mesure)
│
├── solitaire/               # LOGIQUE (aucun Tkinter)
│   ├── __init__.py          ✅
│   ├── exceptions.py        ✅ toutes les exceptions
│   ├── structures.py        ✅ classes Pile et File du cours
│   ├── carte.py             ✅ classe Carte
│   ├── outils.py            ⬜ fonctions sur les Files (dernier élément, copie, couper...)
│   ├── paquet.py            ⬜ classe Paquet (52 cartes + mélange)
│   ├── plateau.py           ⬜ classes Colonne et Plateau
│   ├── regles.py            ⬜ vérification des déplacements
│   ├── coups.py             ⬜ classe Coup (mémorise un coup pour l'annuler)
│   └── partie.py            ⬜ classe Partie (ce que l'interface appelle)
│
├── interface/               # AFFICHAGE (Tkinter)
│   ├── __init__.py          ⬜
│   ├── parametres.py        ⬜ tailles, positions, chemins des images
│   └── fenetre.py           ⬜ fenêtre, dessin du plateau, clics, messages d'erreur
│
└── images/
    ├── cartes/              ✅ 52 faces + dos.png (PNG 130x181, coins arrondis)
    └── fond_plateau.png     ✅ fond vert (1280x720)
```

## Ce que contient chaque fichier

### Racine

| Fichier | Contenu |
|---|---|
| `main.py` | Une fonction `main()` qui crée la fenêtre et lance Tkinter. Rien d'autre, aucune variable globale. |
| `testeur.py` | Tests avec `assert`, un groupe de tests par fonction (`tester_pile`, `tester_carte`...). Lancement : `py testeur.py`. |

### `solitaire/` : la logique

| Fichier | Contenu |
|---|---|
| `exceptions.py` | `SolitaireError` (mère de toutes), `PileVideError`, `FileVideError`, `MouvementInvalideError`, `CarteCacheeError`, `CarteInvalideError`, `PiocheVideError`, `AnnulationImpossibleError`. |
| `structures.py` | `Pile` (`est_vide`, `sommet`, `taille`, `empiler`, `depiler`) et `File` (`est_vide`, `tete`, `taille`, `enfiler`, `defiler`). **Seulement les méthodes du cours**, liste interne privée. |
| `carte.py` | `Carte(valeur, couleur)` : valeur 1 à 13, couleur `coeur/carreau/trefle/pique`, état visible **privé** changé seulement par `retourner()`. `est_visible()`, `est_rouge()`, `nom()`, `nom_image()`. |
| `outils.py` | Fonctions qui n'utilisent que les méthodes de `File` : `dernier(f)`, `retirer_dernier(f)`, `copie(f)`, `couper(f, n)`, `vider_dans(source, destination)`. Nécessaires car une File ne donne accès qu'à sa tête. |
| `paquet.py` | `Paquet` : crée les 52 cartes et les renvoie mélangées dans une **Pile** (mélange fait avec une File, sans liste Python). |
| `plateau.py` | `Colonne` : une **Pile** de cartes cachées + une **File** de cartes visibles, retourne automatiquement la carte du dessous quand les visibles sont vides. `Plateau` : 7 colonnes, pioche (**Pile**), talon (**File**), 4 fondations (**File**, une par couleur), distribution de départ. |
| `regles.py` | Peut-on poser une carte sur une colonne (valeur juste en dessous, couleur rouge/noire opposée, Roi sur colonne vide) ? sur une fondation (même couleur, As puis 2, 3... Roi) ? Lève `MouvementInvalideError` ou `CarteCacheeError`. |
| `coups.py` | `Coup` : retient d'où à où des cartes ont bougé, combien, et si une carte a été retournée, pour pouvoir le défaire. |
| `partie.py` | `Partie` : `piocher()` (3 cartes, ou retourne le talon si la pioche est vide), `deplacer(...)`, `envoyer_en_fondation(...)`, `annuler()` (avec une **Pile de coups**), `est_gagnee()`. |

### `interface/` : l'affichage

| Fichier | Contenu |
|---|---|
| `parametres.py` | Constantes : taille de la fenêtre et des cartes, positions de la pioche, du talon, des fondations et des colonnes, décalages des cartes empilées, chemins des images. |
| `fenetre.py` | Classe `Fenetre` : charge les images (en gardant une référence pour que Tkinter ne les efface pas), dessine le plateau sur un `Canvas`, gère les clics (sélectionner une carte puis cliquer la destination, double-clic = fondation), boutons « Nouvelle partie » et « Annuler ». Attrape `SolitaireError` et affiche le message dans la fenêtre. |

## Qui utilise quoi

```
main.py ──> interface/fenetre.py ──> solitaire/partie.py ──> plateau, regles, coups, paquet
                     │                                          │
                     └──> images/                               └──> carte, structures, outils, exceptions
```

`solitaire/` n'importe jamais `interface/`.

## Rappels du cahier des charges

- Toute zone de cartes **cachées** (pioche, cartes cachées d'une colonne) est une **Pile**.
- Toute zone de cartes **visibles** (talon, cartes visibles d'une colonne, fondations) est une **File**.
- Une carte est un **objet**, jamais un tuple, une liste ou un dictionnaire.
- Aucune liste Python pour remplacer une pile ou une file de cartes.
- Aucune variable globale.
- Les exceptions sont attrapées dans l'interface et affichées au joueur, sans planter.
