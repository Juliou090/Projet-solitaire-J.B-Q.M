import tkinter as tk

from solitaire.carte import COULEURS, Carte
from solitaire.partie import Partie

from .ecran_jeu import EcranJeu
from .menu import EcranMenu, EcranParametres
from .parametres import (DOSSIER_CARTES, HAUTEUR, IMAGE_FOND, LARGEUR,
                         TITRE_FENETRE)


class Fenetre:

    def __init__(self, racine):
        self.racine = racine
        self.racine.title(TITRE_FENETRE)
        self.racine.geometry(f"{LARGEUR}x{HAUTEUR}")
        self.racine.resizable(False, False)
        self.racine.protocol("WM_DELETE_WINDOW", self.quitter)
        self.images = self.charger_images()
        self.ecran = None
        self.afficher_menu()

    def charger_images(self):
        images = {}
        images["fond"] = tk.PhotoImage(file=str(IMAGE_FOND))
        images["dos"] = tk.PhotoImage(file=str(DOSSIER_CARTES / "dos.png"))
        for couleur in COULEURS:
            for valeur in range(1, 14):
                nom = Carte(valeur, couleur).nom_image()
                images[nom] = tk.PhotoImage(file=str(DOSSIER_CARTES / f"{nom}.png"))
        return images

    def fermer_ecran(self):
        if self.ecran is not None:
            self.ecran.detruire()
            self.ecran = None

    def afficher_menu(self):
        self.fermer_ecran()
        self.ecran = EcranMenu(self)

    def afficher_parametres(self):
        self.fermer_ecran()
        self.ecran = EcranParametres(self)

    def lancer_partie(self):
        self.fermer_ecran()
        self.ecran = EcranJeu(self, Partie())

    def quitter(self):
        self.fermer_ecran()
        self.racine.destroy()
