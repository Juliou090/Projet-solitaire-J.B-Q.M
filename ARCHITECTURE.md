# Architecture du projet Solitaire

Règle du cahier des charges : **la logique du jeu est séparée de l'affichage**.
Tout ce qui est dans `solitaire/` fonctionne et se teste **sans Tkinter**. Seul `interface/` importe Tkinter.

Légende : ✅ fait · 🟨 commencé (à compléter) · ⬜ à faire

## État actuel

On peut lancer le jeu (`py main.py`), aller dans le menu, ouvrir les paramètres (vides) et lancer une partie.
Le plateau est distribué et affiché correctement : pioche, talon, 4 fondations, 7 colonnes, avec un minuteur.
**On ne peut encore déplacer aucune carte** : il manque les règles, les coups et les clics.

## Arborescence

```
Projet-solitaire-J.B-Q.M/
├── README.md                ✅ présentation du projet
├── ARCHITECTURE.md          ✅ ce fichier
├── .gitignore               ✅
├── main.py                  ✅ lance le jeu
├── testeur.py               🟨 tests sans fenêtre (à compléter au fur et à mesure)
│
├── solitaire/               # LOGIQUE (aucun Tkinter)
│   ├── __init__.py          ✅
│   ├── exceptions.py        ✅ toutes les exceptions
│   ├── structures.py        ✅ classes Pile et File du cours
│   ├── carte.py             ✅ classe Carte
│   ├── outils.py            🟨 fonctions sur les Files (copie faite, reste dernier, couper...)
│   ├── paquet.py            ✅ classe Paquet (52 cartes + mélange)
│   ├── plateau.py           🟨 classes Colonne et Plateau (distribution faite)
│   ├── regles.py            ⬜ vérification des déplacements
│   ├── coups.py             ⬜ classe Coup (mémorise un coup pour l'annuler)
│   └── partie.py            🟨 classe Partie (création faite, reste les actions)
│
├── interface/               # AFFICHAGE (Tkinter)

│   ├── __init__.py          ✅
│   ├── parametres.py        ✅ tailles, positions, couleurs, polices, chemins des images
│   ├── composants.py        ✅ Bouton, Ecran, rectangle arrondi, texte avec ombre
│   ├── fenetre.py           ✅ fenêtre, chargement des images, passage d'un écran à l'autre
│   ├── menu.py              ✅ écran d'accueil + écran des paramètres
│   └── ecran_jeu.py         🟨 plateau, bandeau, minuteur (reste les clics et les messages d'erreur)
│
└── images/
    ├── cartes/              ✅ 52 faces + dos.png (PNG 130x181, coins arrondis)
    └── fond_plateau.png     ✅ fond vert (1280x720)
```

## Ce que contient chaque fichier

### Racine

| Fichier | Contenu |
|---|---|
| `main.py` | Une fonction `main()` qui crée la fenêtre Tkinter, la `Fenetre`, et lance `mainloop()`. Aucune variable globale. |
| `testeur.py` | Tests avec `assert`, un groupe de tests par fonction (`tester_pile`, `tester_carte`, `tester_paquet`, `tester_distribution`...). Lancement : `py testeur.py`. |

### `solitaire/` : la logique

| Fichier | Fait | Reste à faire |
|---|---|---|
| `exceptions.py` | `SolitaireError` (mère de toutes), `PileVideError`, `FileVideError`, `MouvementInvalideError`, `CarteCacheeError`, `CarteInvalideError`, `PiocheVideError`, `AnnulationImpossibleError`. | — |
| `structures.py` | `Pile` (`est_vide`, `sommet`, `taille`, `empiler`, `depiler`) et `File` (`est_vide`, `tete`, `taille`, `enfiler`, `defiler`). **Seulement les méthodes du cours**, liste interne privée. | — |
| `carte.py` | `Carte(valeur, couleur)` : valeur 1 à 13, couleur `coeur/carreau/trefle/pique`, état visible **privé** changé seulement par `retourner()`. `est_visible()`, `est_rouge()`, `nom()`, `nom_image()`. | — |
| `outils.py` | `copie_file(f)` : renvoie une copie d'une File sans l'abîmer (sert à l'affichage). | `dernier(f)`, `retirer_dernier(f)`, `couper(f, n)`, `vider_dans(source, destination)`. Nécessaires car une File ne donne accès qu'à sa tête. |
| `paquet.py` | `Paquet` : crée les 52 cartes, `melanger()` les renvoie mélangées dans une **Pile** (mélange fait en faisant tourner une File, sans liste Python). | — |
| `plateau.py` | `Colonne` : `cachees` (**Pile**) + `visibles` (**File**). `Plateau` : `pioche` (**Pile**), `talon` (**File**), `fondations` (une **File** par couleur), `colonnes` (7 `Colonne`), `distribuer()` (1 carte dans la 1re colonne, 2 dans la 2e... la dernière visible, le reste dans la pioche). | Retourner automatiquement la carte cachée quand les visibles d'une colonne sont vides. |
| `regles.py` | — | Peut-on poser une carte sur une colonne (valeur juste en dessous, couleur rouge/noire opposée, Roi sur colonne vide) ? sur une fondation (même couleur, As puis 2, 3... Roi) ? Lève `MouvementInvalideError` ou `CarteCacheeError`. |
| `coups.py` | — | `Coup` : retient d'où à où des cartes ont bougé, combien, et si une carte a été retournée, pour pouvoir le défaire. |
| `partie.py` | `Partie` : crée et distribue le plateau, `nb_coups`, `est_gagnee()` (4 fondations de 13 cartes). | `piocher()` (3 cartes, ou retourne le talon si la pioche est vide), `deplacer(...)`, `envoyer_en_fondation(...)`, `annuler()` (avec une **Pile de coups**). |

### `interface/` : l'affichage

| Fichier | Contenu |
|---|---|
| `parametres.py` | Constantes : taille de la fenêtre et des cartes, positions des zones, décalages des cartes empilées, couleurs, polices, chemins des images. |
| `composants.py` | `rectangle_arrondi()`, `texte_ombre()`, classe `Bouton` (dessiné sur le Canvas, change de couleur au survol), classe `Ecran` (un Canvas avec le fond vert, que les autres écrans héritent). |
| `fenetre.py` | Classe `Fenetre` : charge toutes les images une seule fois (en gardant une référence pour que Tkinter ne les efface pas) et passe d'un écran à l'autre (`afficher_menu`, `afficher_parametres`, `lancer_partie`, `quitter`). |
| `menu.py` | `EcranMenu` : éventail des 4 As, titre, boutons Jouer / Paramètres / Quitter. `EcranParametres` : panneau vide avec un bouton Retour. |
| `ecran_jeu.py` | `EcranJeu` : bandeau du haut (titre, minuteur, Nouvelle partie, Menu, Quitter), pied de page (coups, mode, cartes restantes dans la pioche), dessin de la pioche, du talon, des fondations et des colonnes. **À ajouter** : les clics (sélectionner une carte puis la destination, double-clic = fondation), le bouton « Annuler », l'animation, et attraper `SolitaireError` pour afficher le message au joueur. |

## Qui utilise quoi

```
main.py ──> interface/fenetre.py ──> menu.py, ecran_jeu.py ──> composants.py, parametres.py
                     │                         │
                     └──> images/              └──> solitaire/partie.py ──> plateau, paquet (+ regles, coups à venir)
                                                                     │
                                                                     └──> carte, structures, outils, exceptions
```

`solitaire/` n'importe jamais `interface/`.

## Rappels du cahier des charges

- Toute zone de cartes **cachées** (pioche, cartes cachées d'une colonne) est une **Pile**.
- Toute zone de cartes **visibles** (talon, cartes visibles d'une colonne, fondations) est une **File**.
- Une carte est un **objet**, jamais un tuple, une liste ou un dictionnaire.
- Aucune liste Python pour remplacer une pile ou une file de cartes.
- Aucune variable globale.
- Les exceptions sont attrapées dans l'interface et affichées au joueur, sans planter.
