# Dans ce fichier, on fait la fenêtre principale du jeu.
# Elle charge toutes les images une seule fois, garde les options choisies dans
# les paramètres, et passe d'un écran à l'autre (menu, paramètres, jeu).

import random
import tkinter as tk
from tkinter import messagebox

from solitaire.carte import COULEURS, Carte
from solitaire.experimental import est_faisable
from solitaire.partie import Partie

from .ecran_jeu import EcranJeu
from .menu import EcranMenu, EcranParametres, EcranRegles
from .parametres import (COULEUR_TEXTE, DOS_CARTES, DOSSIER_CARTES, HAUTEUR,
                         IMAGE_FOND, LARGEUR, POLICE_BOUTON, TITRE_FENETRE)

ESSAIS_PARTIE_FAISABLE = 15


class Fenetre:
    """Notre fenêtre principale : elle contient un seul écran à la fois."""

    def __init__(self, racine):
        """On règle la fenêtre, on charge les images, on met les options par défaut
        et on affiche le menu."""
        self.racine = racine
        self.racine.title(TITRE_FENETRE)
        self.racine.geometry(f"{LARGEUR}x{HAUTEUR}")
        self.racine.resizable(False, False)
        self.racine.protocol("WM_DELETE_WINDOW", self.quitter)  # la croix de la fenêtre (voir DICTIONNAIRE [D18])
        self.images = self.charger_images()
        self.options = {"minuteur": True, "faisable": False, "dos": "dos", "pioche": 3}
        self.ecran = None
        self.afficher_menu()

    def charger_images(self):
        """On charge le fond, tous les dos et les 52 cartes dans un dictionnaire.
        On garde ce dictionnaire dans la fenêtre : sinon Tkinter efface les images
        et les cartes deviennent invisibles (voir DICTIONNAIRE [D11])."""
        images = {}
        images["fond"] = tk.PhotoImage(file=str(IMAGE_FOND))
        for nom, titre in DOS_CARTES:
            images[nom] = tk.PhotoImage(file=str(DOSSIER_CARTES / f"{nom}.png"))
        for couleur in COULEURS:
            for valeur in range(1, 14):
                nom = Carte(valeur, couleur).nom_image()
                images[nom] = tk.PhotoImage(file=str(DOSSIER_CARTES / f"{nom}.png"))
        return images

    def fermer_ecran(self):
        """On ferme l'écran affiché, s'il y en a un."""
        if self.ecran is not None:
            self.ecran.detruire()
            self.ecran = None

    def afficher_menu(self):
        """On affiche le menu d'accueil."""
        self.fermer_ecran()
        self.ecran = EcranMenu(self)

    def afficher_parametres(self):
        """On affiche l'écran des paramètres."""
        self.fermer_ecran()
        self.ecran = EcranParametres(self)

    def afficher_regles(self):
        """On affiche l'écran des règles."""
        self.fermer_ecran()
        self.ecran = EcranRegles(self)

    def basculer_option(self, nom):
        """On active une option si elle était désactivée, et inversement,
        puis on réaffiche les paramètres pour voir le changement."""
        self.options[nom] = not self.options[nom]
        self.afficher_parametres()

    def changer_pioche(self):
        """On passe de 3 cartes piochées à 1 carte, et inversement."""
        if self.options["pioche"] == 3:
            self.options["pioche"] = 1
        else:
            self.options["pioche"] = 3
        self.afficher_parametres()

    def changer_dos(self, sens):
        """On passe au dos de cartes suivant (sens = 1) ou précédent (sens = -1).
        Le % nous fait revenir au premier dos après le dernier, et inversement."""
        numero = 0
        for position in range(len(DOS_CARTES)):
            if DOS_CARTES[position][0] == self.options["dos"]:
                numero = position
        numero = (numero + sens) % len(DOS_CARTES)
        self.options["dos"] = DOS_CARTES[numero][0]
        self.afficher_parametres()

    def choisir_graine(self):
        """On choisit le nombre qui sert à mélanger le paquet (la « graine », voir DICTIONNAIRE [D12]).
        Si l'option expérimentale est activée, on cherche une graine qui donne une partie faisable."""
        graine = random.randrange(1000000)
        if not self.options["faisable"]:
            return graine
        message = self.ecran.canvas.create_text(LARGEUR // 2, HAUTEUR // 2, font=POLICE_BOUTON,
                                                fill=COULEUR_TEXTE, text="Recherche d'une partie faisable...")
        for essai in range(1, ESSAIS_PARTIE_FAISABLE + 1):
            self.ecran.canvas.itemconfigure(
                message, text=f"Recherche d'une partie faisable... ({essai}/{ESSAIS_PARTIE_FAISABLE})")
            self.racine.update_idletasks()  # on affiche le message à chaque essai (voir DICTIONNAIRE [D17])
            if est_faisable(graine, self.options["pioche"]):
                return graine
            graine = random.randrange(1000000)
        messagebox.showinfo("Parties faisables",  # voir DICTIONNAIRE [D22]
                            "Aucune partie faisable n'a été trouvée après plusieurs essais.\n"
                            "Une partie normale va être lancée.")
        return graine

    def lancer_partie(self):
        """On crée une nouvelle partie et on affiche l'écran de jeu."""
        graine = self.choisir_graine()
        self.fermer_ecran()
        self.ecran = EcranJeu(self, Partie(graine, self.options["pioche"]))

    def quitter(self):
        """On ferme l'écran puis toute la fenêtre."""
        self.fermer_ecran()
        self.racine.destroy()
