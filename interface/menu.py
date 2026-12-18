# Dans ce fichier, on fait les deux écrans « hors jeu » :
# le menu d'accueil (Jouer, Paramètres, Quitter) et l'écran des paramètres.

from .composants import Bouton, Ecran, panneau_regles, rectangle_arrondi, texte_ombre
from .parametres import (DOS_CARTES, COULEUR_BOUTON_ROUGE, COULEUR_BOUTON_ROUGE_SURVOL,
                         COULEUR_LISERE, COULEUR_PANNEAU, COULEUR_TEXTE,
                         COULEUR_TEXTE_DOUX, HAUTEUR, LARGEUR, POLICE_BOUTON,
                         POLICE_PETIT_BOUTON, POLICE_SOUS_TITRE, POLICE_TEXTE,
                         POLICE_TITRE, POLICE_TITRE_ECRAN)


class EcranMenu(Ecran):
    """Notre menu d'accueil."""

    def __init__(self, fenetre):
        """On dessine l'éventail de cartes, le titre et les boutons."""
        super().__init__(fenetre)
        self.dessiner_eventail()
        self.dessiner_titre()
        self.dessiner_boutons()

    def dessiner_eventail(self):
        """On dessine les 4 As en éventail au-dessus du titre."""
        noms = ["as_pique", "as_coeur", "as_trefle", "as_carreau"]
        centre = LARGEUR // 2
        for numero in range(len(noms)):
            x = centre + (numero - 1.5) * 70
            y = 165 + abs(numero - 1.5) * 12
            self.canvas.create_image(x, y, image=self.fenetre.images[noms[numero]])

    def dessiner_titre(self):
        """On dessine le titre « SOLITAIRE » et le sous-titre."""
        centre = LARGEUR // 2
        texte_ombre(self.canvas, centre, 315, "SOLITAIRE", POLICE_TITRE, COULEUR_LISERE, 4)
        self.canvas.create_line(centre - 230, 365, centre + 230, 365, fill=COULEUR_LISERE, width=2)
        texte_ombre(self.canvas, centre, 392, "Projet NSI · Piles et Files",
                    POLICE_SOUS_TITRE, COULEUR_TEXTE, 2)

    def dessiner_boutons(self):
        """On dessine les boutons Jouer, Paramètres et Quitter, et un petit bouton Règles dans le coin."""
        centre = LARGEUR // 2
        Bouton(self.canvas, centre, 465, 280, 54, "Jouer", self.fenetre.lancer_partie)
        Bouton(self.canvas, centre, 530, 280, 54, "Paramètres", self.fenetre.afficher_parametres)
        Bouton(self.canvas, centre, 595, 280, 54, "Quitter", self.fenetre.quitter,
               COULEUR_BOUTON_ROUGE, COULEUR_BOUTON_ROUGE_SURVOL)
        Bouton(self.canvas, LARGEUR - 90, 40, 130, 40, "? Règles", self.fenetre.afficher_regles,
               police=POLICE_PETIT_BOUTON)
        texte_ombre(self.canvas, centre, HAUTEUR - 22, "J.B · Q.M  —  NSI 2026-2027",
                    POLICE_TEXTE, COULEUR_TEXTE_DOUX, 1)


class EcranRegles(Ecran):
    """Notre écran des règles, ouvert depuis le petit bouton du menu."""

    def __init__(self, fenetre):
        """On dessine le panneau des règles, avec un bouton pour revenir au menu."""
        super().__init__(fenetre)
        panneau_regles(self.canvas, "Retour", self.fenetre.afficher_menu)


class EcranParametres(Ecran):
    """Notre écran des paramètres : chaque option a un bouton Oui / Non."""

    def __init__(self, fenetre):
        """On dessine le panneau, une ligne par option, et le bouton Retour."""
        super().__init__(fenetre)
        centre = LARGEUR // 2
        rectangle_arrondi(self.canvas, centre - 340, 40, centre + 340, 690, 24,
                          fill=COULEUR_PANNEAU, outline=COULEUR_LISERE, width=3)
        texte_ombre(self.canvas, centre, 90, "Paramètres", POLICE_TITRE_ECRAN, COULEUR_LISERE)
        self.canvas.create_line(centre - 180, 130, centre + 180, 130, fill=COULEUR_LISERE, width=2)
        self.dessiner_option(170, "minuteur", "Afficher le minuteur",
                             "Le temps passé s'affiche en haut de l'écran de jeu.")
        self.dessiner_option(245, "faisable", "Parties faisables (expérimental)",
                             "Le jeu vérifie qu'on peut gagner avant de distribuer (quelques secondes).")
        self.dessiner_choix_pioche(335)
        self.dessiner_choix_dos(505)
        Bouton(self.canvas, centre, 655, 240, 46, "Retour", self.fenetre.afficher_menu)

    def dessiner_option(self, y, nom, titre, explication):
        """On dessine une option : son titre, une petite explication et un bouton Oui / Non.
        Quand on clique sur le bouton, la fenêtre inverse l'option (voir DICTIONNAIRE [D13])."""
        gauche = LARGEUR // 2 - 300
        self.canvas.create_text(gauche, y - 12, text=titre, anchor="w",
                                font=POLICE_BOUTON, fill=COULEUR_TEXTE)
        self.canvas.create_text(gauche, y + 6, text=explication, anchor="nw",
                                font=POLICE_TEXTE, fill=COULEUR_TEXTE_DOUX, width=470)
        if self.fenetre.options[nom]:
            texte = "Oui"
        else:
            texte = "Non"
        Bouton(self.canvas, LARGEUR // 2 + 250, y, 90, 40, texte,
               lambda: self.fenetre.basculer_option(nom), police=POLICE_PETIT_BOUTON)

    def dessiner_choix_pioche(self, y):
        """On dessine le choix du nombre de cartes piochées : 3 (règle du cahier des charges) ou 1."""
        gauche = LARGEUR // 2 - 300
        self.canvas.create_text(gauche, y - 12, text="Cartes piochées", anchor="w",
                                font=POLICE_BOUTON, fill=COULEUR_TEXTE)
        self.canvas.create_text(gauche, y + 6, text="3 cartes : la règle du cahier des charges.\n1 carte : plus facile.",
                                anchor="nw", font=POLICE_TEXTE, fill=COULEUR_TEXTE_DOUX)
        if self.fenetre.options["pioche"] == 3:
            texte = "3 cartes (cahier des charges)"
        else:
            texte = "1 carte"
        Bouton(self.canvas, LARGEUR // 2 + 210, y, 230, 40, texte, self.fenetre.changer_pioche,
               police=POLICE_PETIT_BOUTON)

    def dessiner_choix_dos(self, y):
        """On dessine le choix du dos des cartes : le dos actuel au milieu, son nom,
        et deux flèches pour passer au dos précédent ou suivant."""
        gauche = LARGEUR // 2 - 300
        self.canvas.create_text(gauche, y - 90, text="Dos des cartes", anchor="w",
                                font=POLICE_BOUTON, fill=COULEUR_TEXTE)
        self.canvas.create_text(gauche, y - 72, text="Clique sur les flèches\npour changer de dos.",
                                anchor="nw", font=POLICE_TEXTE, fill=COULEUR_TEXTE_DOUX)
        nom_dos = self.fenetre.options["dos"]
        titre = ""
        for nom, texte in DOS_CARTES:
            if nom == nom_dos:
                titre = texte
        centre = LARGEUR // 2 + 120
        self.canvas.create_image(centre, y - 10, image=self.fenetre.images[nom_dos])
        self.canvas.create_text(centre, y + 98, text=titre, font=POLICE_TEXTE, fill=COULEUR_TEXTE_DOUX)
        Bouton(self.canvas, centre - 120, y - 10, 50, 50, "◀", lambda: self.fenetre.changer_dos(-1),
               police=POLICE_BOUTON)
        Bouton(self.canvas, centre + 120, y - 10, 50, 50, "▶", lambda: self.fenetre.changer_dos(1),
               police=POLICE_BOUTON)
