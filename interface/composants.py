# Dans ce fichier, on range les petits morceaux d'interface qui servent partout :
# un rectangle aux coins arrondis, un texte avec une ombre, un bouton dessiné
# sur le Canvas et la classe Ecran dont héritent tous nos écrans.

import tkinter as tk

from .parametres import (COULEUR_BOUTON, COULEUR_BOUTON_SURVOL, COULEUR_LISERE,
                         COULEUR_OMBRE_TEXTE, COULEUR_PANNEAU, COULEUR_TEXTE,
                         COULEUR_TEXTE_DOUX, HAUTEUR, LARGEUR, POLICE_BOUTON,
                         POLICE_TEXTE, POLICE_TITRE_ECRAN, TEXTE_REGLES)


def rectangle_arrondi(canvas, x1, y1, x2, y2, rayon, **options):
    """On dessine un rectangle aux coins arrondis : c'est un polygone « lissé » (smooth).
    Les **options sont passées telles quelles à Tkinter (voir DICTIONNAIRE [D15])."""
    points = [x1 + rayon, y1, x2 - rayon, y1, x2, y1, x2, y1 + rayon,
              x2, y2 - rayon, x2, y2, x2 - rayon, y2, x1 + rayon, y2,
              x1, y2, x1, y2 - rayon, x1, y1 + rayon, x1, y1]
    return canvas.create_polygon(points, smooth=True, **options)


def texte_ombre(canvas, x, y, texte, police, couleur, decalage=3, **options):
    """On écrit un texte avec une ombre : le même texte en foncé, un peu décalé, puis le vrai par-dessus."""
    canvas.create_text(x + decalage, y + decalage, text=texte, font=police,
                       fill=COULEUR_OMBRE_TEXTE, **options)
    return canvas.create_text(x, y, text=texte, font=police, fill=couleur, **options)


def panneau_regles(canvas, texte_bouton, action, etiquette=""):
    """On dessine le panneau des règles au milieu de l'écran, avec un bouton en bas.
    On s'en sert dans l'écran des règles du menu ET par-dessus la partie (bouton « ? »).
    Tous les dessins ont l'étiquette donnée, pour pouvoir effacer le panneau d'un coup.
    canvas.bbox(texte) nous donne le rectangle occupé par un texte : on s'en sert pour
    placer la rubrique suivante juste en dessous, quelle que soit la longueur du texte
    (voir DICTIONNAIRE [D21])."""
    centre = LARGEUR // 2
    rectangle_arrondi(canvas, centre - 440, 40, centre + 440, 680, 24, fill=COULEUR_PANNEAU,
                      outline=COULEUR_LISERE, width=3, tags=etiquette)
    texte_ombre(canvas, centre, 90, "Règles du jeu", POLICE_TITRE_ECRAN, COULEUR_LISERE, tags=etiquette)
    y = 140
    for titre, explication in TEXTE_REGLES:
        canvas.create_text(centre - 400, y, text=titre, anchor="nw", font=POLICE_BOUTON,
                           fill=COULEUR_LISERE, tags=etiquette)
        texte = canvas.create_text(centre - 230, y + 2, text=explication, anchor="nw", width=630,
                                   font=POLICE_TEXTE, fill=COULEUR_TEXTE, tags=etiquette)
        bas_du_texte = canvas.bbox(texte)[3]
        y = bas_du_texte + 16
    Bouton(canvas, centre, 635, 200, 46, texte_bouton, action, etiquette=etiquette)


class Bouton:
    """Notre bouton dessiné sur le Canvas, qui change de couleur quand la souris passe dessus."""

    def __init__(self, canvas, x, y, largeur, hauteur, texte, action,
                 couleur=COULEUR_BOUTON, couleur_survol=COULEUR_BOUTON_SURVOL,
                 police=POLICE_BOUTON, etiquette=""):
        """On dessine le bouton et on relie la souris à ses fonctions.
        Tous les dessins du bouton ont la même étiquette, pour réagir ensemble (voir DICTIONNAIRE [D8]).
        `action` est la fonction à appeler quand on clique.
        `etiquette` est une étiquette en plus, pour pouvoir effacer le bouton avec d'autres dessins."""
        self.canvas = canvas
        self.action = action
        self.couleur = couleur
        self.couleur_survol = couleur_survol
        self.tag = f"bouton_{id(self)}"
        etiquettes = (self.tag, etiquette)
        self.fond = rectangle_arrondi(canvas, x - largeur / 2, y - hauteur / 2,
                                      x + largeur / 2, y + hauteur / 2, 14,
                                      fill=couleur, outline=COULEUR_LISERE, width=2,
                                      tags=etiquettes)
        canvas.create_text(x, y, text=texte, font=police, fill=COULEUR_TEXTE, tags=etiquettes)
        canvas.tag_bind(self.tag, "<Enter>", self.survoler)
        canvas.tag_bind(self.tag, "<Leave>", self.quitter_survol)
        canvas.tag_bind(self.tag, "<Button-1>", self.cliquer)

    def survoler(self, evenement):
        """Quand la souris arrive sur le bouton, on l'éclaircit et on affiche une main."""
        self.canvas.itemconfigure(self.fond, fill=self.couleur_survol)
        self.canvas.configure(cursor="hand2")

    def quitter_survol(self, evenement):
        """Quand la souris quitte le bouton, on remet sa couleur normale."""
        self.canvas.itemconfigure(self.fond, fill=self.couleur)
        self.canvas.configure(cursor="")

    def cliquer(self, evenement):
        """Quand on clique sur le bouton, on appelle son action."""
        self.action()


class Ecran:
    """Notre écran de base : un Canvas de la taille de la fenêtre, avec le fond vert.
    Le menu, les paramètres et le jeu en héritent (voir DICTIONNAIRE [D16] pour super())."""

    def __init__(self, fenetre):
        """On crée le Canvas et on dessine le fond."""
        self.fenetre = fenetre
        self.canvas = tk.Canvas(fenetre.racine, width=LARGEUR, height=HAUTEUR,
                                highlightthickness=0, borderwidth=0)
        self.canvas.pack()
        self.canvas.create_image(0, 0, image=fenetre.images["fond"], anchor="nw")

    def detruire(self):
        """On efface le Canvas (et donc tout l'écran)."""
        self.canvas.destroy()
