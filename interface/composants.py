import tkinter as tk

from .parametres import (COULEUR_BOUTON, COULEUR_BOUTON_SURVOL, COULEUR_LISERE,
                         COULEUR_OMBRE_TEXTE, COULEUR_TEXTE, HAUTEUR, LARGEUR,
                         POLICE_BOUTON)


def rectangle_arrondi(canvas, x1, y1, x2, y2, rayon, **options):
    points = [x1 + rayon, y1, x2 - rayon, y1, x2, y1, x2, y1 + rayon,
              x2, y2 - rayon, x2, y2, x2 - rayon, y2, x1 + rayon, y2,
              x1, y2, x1, y2 - rayon, x1, y1 + rayon, x1, y1]
    return canvas.create_polygon(points, smooth=True, **options)


def texte_ombre(canvas, x, y, texte, police, couleur, decalage=3, **options):
    canvas.create_text(x + decalage, y + decalage, text=texte, font=police,
                       fill=COULEUR_OMBRE_TEXTE, **options)
    return canvas.create_text(x, y, text=texte, font=police, fill=couleur, **options)


class Bouton:

    def __init__(self, canvas, x, y, largeur, hauteur, texte, action,
                 couleur=COULEUR_BOUTON, couleur_survol=COULEUR_BOUTON_SURVOL,
                 police=POLICE_BOUTON):
        self.canvas = canvas
        self.action = action
        self.couleur = couleur
        self.couleur_survol = couleur_survol
        self.tag = f"bouton_{id(self)}"
        self.fond = rectangle_arrondi(canvas, x - largeur / 2, y - hauteur / 2,
                                      x + largeur / 2, y + hauteur / 2, 14,
                                      fill=couleur, outline=COULEUR_LISERE, width=2,
                                      tags=self.tag)
        canvas.create_text(x, y, text=texte, font=police, fill=COULEUR_TEXTE, tags=self.tag)
        canvas.tag_bind(self.tag, "<Enter>", self.survoler)
        canvas.tag_bind(self.tag, "<Leave>", self.quitter_survol)
        canvas.tag_bind(self.tag, "<Button-1>", self.cliquer)

    def survoler(self, evenement):
        self.canvas.itemconfigure(self.fond, fill=self.couleur_survol)
        self.canvas.configure(cursor="hand2")

    def quitter_survol(self, evenement):
        self.canvas.itemconfigure(self.fond, fill=self.couleur)
        self.canvas.configure(cursor="")

    def cliquer(self, evenement):
        self.action()


class Ecran:

    def __init__(self, fenetre):
        self.fenetre = fenetre
        self.canvas = tk.Canvas(fenetre.racine, width=LARGEUR, height=HAUTEUR,
                                highlightthickness=0, borderwidth=0)
        self.canvas.pack()
        self.canvas.create_image(0, 0, image=fenetre.images["fond"], anchor="nw")

    def detruire(self):
        self.canvas.destroy()
