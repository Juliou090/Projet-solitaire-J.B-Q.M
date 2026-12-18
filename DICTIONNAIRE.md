# Dictionnaire du code — Solitaire

> **À quoi sert ce fichier ?**
> Quand tu lis le code et que tu tombes sur quelque chose qu'on n'a pas vu en cours,
> cherche-le ici. Chaque entrée a un numéro (ex. `[D7]`), et ce numéro est écrit dans
> les commentaires du code, à l'endroit où on s'en sert.
>
> On explique à chaque fois **ce que ça fait** et **pourquoi on l'a utilisé**.

---

## Sommaire

- **Python**
  - [D1] `Path(__file__)` : trouver les images sur n'importe quel PC
  - [D2] `if __name__ == "__main__":`
  - [D4] `dictionnaire.get(cle, valeur_par_defaut)`
  - [D5] `__repr__` : comment un objet s'affiche
  - [D6] `try / except ... as erreur` et `raise`
  - [D12] `random.Random(graine)` : un mélange qu'on peut refaire
  - [D13] `lambda` : une petite fonction sans nom
  - [D14] `a if condition else b` : le « si » sur une ligne
  - [D15] `*arguments` et `**options`
  - [D16] `super().__init__(...)` : l'héritage
  - [D19] `f"{minutes:02d}"` : écrire un nombre sur 2 chiffres
- **Tkinter**
  - [D7] `bind` : relier la souris à une fonction
  - [D8] Les étiquettes (`tags`) du Canvas
  - [D9] `canvas.move` : faire glisser des dessins
  - [D10] `after` et `after_cancel` : le minuteur
  - [D11] Garder une référence aux images
  - [D17] `update_idletasks` : afficher tout de suite
  - [D18] `protocol("WM_DELETE_WINDOW", ...)` : la croix de la fenêtre
  - [D21] `canvas.bbox` : la place prise par un dessin
  - [D22] `messagebox.showinfo` : afficher une fenêtre d'information
- **Algorithmique**
  - [D20] Le retour sur trace (fichier `experimental.py`)

---

# Python

## [D1] `Path(__file__)` : trouver les images sur n'importe quel PC

`__file__` contient le chemin du fichier Python en cours (ici `interface/parametres.py`).
`Path` (du module `pathlib`) permet de manipuler ce chemin facilement :

```python
DOSSIER_IMAGES = Path(__file__).resolve().parent.parent / "images"
```

- `.resolve()` donne le chemin complet ;
- `.parent` remonte d'un dossier (`interface/`), puis encore `.parent` (le dossier du projet) ;
- `/ "images"` ajoute le dossier `images` au bout.

**Pourquoi :** si on écrivait `C:\Users\...\images`, le jeu ne marcherait que sur un seul PC.
Comme ça, il marche partout, quel que soit l'endroit où le dossier est copié.

## [D2] `if __name__ == "__main__":`

Python met `__name__` à `"__main__"` seulement pour le fichier qu'on lance (`py main.py`).
Si un autre fichier fait `import main`, le jeu ne se lance pas tout seul.

## [D4] `dictionnaire.get(cle, valeur_par_defaut)`

Comme `dictionnaire[cle]`, mais si la clé n'existe pas, renvoie la valeur par défaut au lieu de planter.

```python
NOMS_VALEURS = {1: "As", 11: "Valet", 12: "Dame", 13: "Roi"}
NOMS_VALEURS.get(12, "12")   # "Dame"
NOMS_VALEURS.get(7, "7")     # "7" (7 n'est pas dans le dictionnaire)
```

**Pourquoi :** ça évite une longue suite de `if / elif` pour les noms des cartes.

## [D5] `__repr__` : comment un objet s'affiche

Quand on fait `print(carte)`, Python appelle `carte.__repr__()` et affiche le texte renvoyé.
Sans ça, on verrait `<Carte object at 0x0000...>`.

**Pourquoi :** c'est pratique pour chercher une erreur dans les tests.

## [D6] `try / except ... as erreur` et `raise`

```python
try:
    action()                          # on essaie
except SolitaireError as erreur:      # si une erreur du jeu arrive...
    afficher_message(str(erreur))     # ...on récupère son message
```

- `raise MouvementInvalideError("message")` **lève** une erreur : la fonction s'arrête là.
- `except` **attrape** l'erreur. `as erreur` donne accès à l'erreur, et `str(erreur)` à son message.
- Comme toutes nos exceptions héritent de `SolitaireError`, un seul `except` les attrape toutes.

**Pourquoi :** le cahier des charges demande que les erreurs soient attrapées dans
l'interface et affichées au joueur, sans que le programme plante.

## [D12] `random.Random(graine)` : un mélange qu'on peut refaire

`random.Random(graine)` crée un générateur de hasard. Avec la **même graine** (un nombre),
il donne **toujours** les mêmes tirages, donc le même mélange.

**Pourquoi :** dans les tests, `Partie(1)` donne toujours la même partie, donc on peut
vérifier des résultats précis. Et pour l'option « parties faisables », on teste une
graine, puis on crée la vraie partie avec cette même graine.

## [D13] `lambda` : une petite fonction sans nom

```python
Bouton(..., lambda: self.fenetre.basculer_option(nom))
```

Un `Bouton` a besoin d'une fonction **sans argument** à appeler au clic. Or `basculer_option`
a besoin du nom de l'option. `lambda: ...` fabrique une petite fonction sans argument qui,
quand on l'appelle, fait `self.fenetre.basculer_option(nom)`.

## [D14] `a if condition else b` : le « si » sur une ligne

```python
dessus = None if cible.est_vide() else dernier(cible)
```

C'est la même chose que :

```python
if cible.est_vide():
    dessus = None
else:
    dessus = dernier(cible)
```

## [D15] `*arguments` et `**options`

- `def jouer(self, action, *arguments)` : `*arguments` récupère **tous** les arguments en plus,
  quel que soit leur nombre. Ensuite, `action(*arguments)` les redonne à `action`.
  Comme ça, la même fonction `jouer` marche pour `piocher()` (0 argument) et pour
  `deplacer(origine, destination, nb_cartes)` (3 arguments).
- `**options` fait la même chose pour les arguments nommés (`fill="red", width=2...`) :
  on les transmet tels quels à Tkinter.
- Dans `jouer`, `auto=True` placé après `*arguments` est un argument nommé : on peut le passer
  à `False` pour ne pas relancer la fin automatique après « Annuler ».

## [D16] `super().__init__(...)` : l'héritage

`class EcranJeu(Ecran)` veut dire que `EcranJeu` **hérite** de `Ecran` : il a toutes ses méthodes.
`super().__init__(fenetre)` appelle le `__init__` de `Ecran` (qui crée le Canvas et le fond),
puis on ajoute ce qui est propre à l'écran de jeu.

**Pourquoi :** les trois écrans ont tous un Canvas avec le fond vert, on ne l'écrit qu'une fois.

## [D19] `f"{minutes:02d}"` : écrire un nombre sur 2 chiffres

Dans une f-string, `:02d` veut dire « nombre entier, sur 2 chiffres, complété par des 0 ».
`f"{5:02d}"` donne `"05"`. C'est ce qui affiche le minuteur comme `03:07`.

---

# Tkinter

## [D7] `bind` : relier la souris à une fonction

```python
self.canvas.bind("<ButtonPress-1>", self.appuyer)     # on appuie sur le clic gauche
self.canvas.bind("<B1-Motion>", self.glisser)         # on bouge en gardant le clic appuyé
self.canvas.bind("<ButtonRelease-1>", self.relacher)  # on relâche le clic
self.canvas.bind("<Double-Button-1>", self.double_clic)
self.canvas.bind("<Motion>", self.survoler)           # on bouge sans cliquer
```

À chaque fois, Tkinter appelle la fonction avec un objet `evenement`.
`evenement.x` et `evenement.y` donnent la position de la souris dans le Canvas.

**Comment on déplace une carte :**
1. `appuyer` : on regarde quelle carte est sous la souris (avec des tests de rectangles,
   la fonction `dans_rectangle`). On retient d'où elle vient et combien de cartes on prend.
2. `glisser` : à chaque mouvement, on déplace les cartes de la même distance que la souris.
3. `relacher` : on regarde au-dessus de quelle colonne ou fondation on lâche, et on demande
   à la `Partie` de faire le déplacement. Si c'est interdit, elle lève une exception.

## [D8] Les étiquettes (`tags`) du Canvas

Quand on dessine sur un Canvas, on peut donner une étiquette au dessin :
`create_image(..., tags="plateau")`. Ensuite, on agit sur **tous** les dessins qui ont cette étiquette :

- `canvas.delete("plateau")` efface toutes les cartes d'un coup (avant de tout redessiner) ;
- `canvas.move("main", dx, dy)` déplace toutes les cartes que le joueur tient ;
- `canvas.tag_bind(etiquette, "<Button-1>", ...)` : un clic sur n'importe quel morceau du bouton.

## [D9] `canvas.move` : faire glisser des dessins

`canvas.move("main", dx, dy)` décale les dessins de `dx` pixels vers la droite et `dy` vers le bas.
On calcule `dx` et `dy` comme la différence entre la nouvelle et l'ancienne position de la souris.

**Pourquoi :** c'est beaucoup plus fluide que de tout effacer et tout redessiner à chaque mouvement.

## [D10] `after` et `after_cancel` : le minuteur

`canvas.after(1000, fonction)` demande à Tkinter d'appeler `fonction` dans 1000 ms (1 seconde).
Dans `avancer_minuteur`, on rappelle `after` à la fin : la fonction se relance toute seule
chaque seconde. `after` renvoie un numéro ; `after_cancel(numero)` annule l'appel prévu.

**Pourquoi :** on ne peut pas faire une boucle `while True` avec `time.sleep`, sinon la fenêtre
se bloque. On s'en sert aussi pour effacer les messages d'erreur au bout de 3 secondes.

## [D11] Garder une référence aux images

Si une `PhotoImage` n'est rangée nulle part (juste dans une variable locale), Python l'efface
à la fin de la fonction, et la carte devient **invisible** sur le Canvas.
C'est pour ça que toutes les images sont dans le dictionnaire `self.images` de la fenêtre.

## [D17] `update_idletasks` : afficher tout de suite

Normalement, Tkinter redessine la fenêtre quand le programme « attend ». Pendant la recherche
d'une partie faisable, le programme calcule pendant quelques secondes sans attendre :
`update_idletasks()` force l'affichage du message « Recherche d'une partie faisable... » avant.

## [D18] `protocol("WM_DELETE_WINDOW", ...)` : la croix de la fenêtre

Ça indique quelle fonction appeler quand on clique sur la croix de la fenêtre.
On appelle `quitter`, qui arrête proprement le minuteur avant de fermer.

## [D21] `canvas.bbox` : la place prise par un dessin

`canvas.bbox(dessin)` renvoie le rectangle occupé par un dessin : `(gauche, haut, droite, bas)`.
Dans le panneau des règles, un texte long passe sur plusieurs lignes : on prend son `bas`
(l'élément numéro 3) pour écrire la rubrique suivante juste en dessous, sans chevauchement.

## [D22] `messagebox.showinfo` : afficher une fenêtre d'information

`messagebox.showinfo("Titre", "Texte")` ouvre une petite fenêtre avec un bouton OK.
On l'utilise dans `fenetre.py` quand l'option « parties faisables » ne trouve aucune
graine après 15 essais : le joueur est prévenu et une partie normale est lancée.

**Pourquoi :** on ne peut pas afficher un message dans le pied de page depuis le menu,
donc une boîte de dialogue de Tkinter fait le travail.

---

# Algorithmique

## [D20] Le retour sur trace (fichier `experimental.py`)

Pour savoir si une partie peut être gagnée, le `Solveur` essaie les coups un par un :

1. on joue un coup ;
2. on cherche (récursivement) une victoire à partir de la nouvelle position ;
3. on **annule** le coup avec `partie.annuler()` (la Pile de coups) ;
4. si la recherche a trouvé une victoire, on s'arrête ; sinon on essaie le coup suivant.

Pour ne pas tourner en rond, on résume chaque position en un texte (`etat()`) et on le
range dans le dictionnaire `deja_vues` : si une position a déjà été vue, on ne la recherche pas.
On s'arrête aussi après 4000 positions, sinon ça pourrait durer très longtemps.

**Limite :** si le solveur ne trouve rien avant la limite, la partie est considérée comme
« pas faisable », alors qu'elle l'est peut-être. C'est pour ça que l'option est « expérimentale ».
