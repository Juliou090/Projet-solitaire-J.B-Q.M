from .composants import Bouton, Ecran, rectangle_arrondi, texte_ombre
from .parametres import (COULEUR_BOUTON_ROUGE, COULEUR_BOUTON_ROUGE_SURVOL,
                         COULEUR_LISERE, COULEUR_PANNEAU, COULEUR_TEXTE,
                         COULEUR_TEXTE_DOUX, HAUTEUR, LARGEUR, POLICE_SOUS_TITRE,
                         POLICE_TEXTE, POLICE_TITRE, POLICE_TITRE_ECRAN)


class EcranMenu(Ecran):

    def __init__(self, fenetre):
        super().__init__(fenetre)
        self.dessiner_eventail()
        self.dessiner_titre()
        self.dessiner_boutons()

    def dessiner_eventail(self):
        noms = ["as_pique", "as_coeur", "as_trefle", "as_carreau"]
        centre = LARGEUR // 2
        for numero in range(len(noms)):
            x = centre + (numero - 1.5) * 70
            y = 165 + abs(numero - 1.5) * 12
            self.canvas.create_image(x, y, image=self.fenetre.images[noms[numero]])

    def dessiner_titre(self):
        centre = LARGEUR // 2
        texte_ombre(self.canvas, centre, 315, "SOLITAIRE", POLICE_TITRE, COULEUR_LISERE, 4)
        self.canvas.create_line(centre - 230, 365, centre + 230, 365, fill=COULEUR_LISERE, width=2)
        texte_ombre(self.canvas, centre, 392, "Projet NSI · Piles et Files",
                    POLICE_SOUS_TITRE, COULEUR_TEXTE, 2)

    def dessiner_boutons(self):
        centre = LARGEUR // 2
        Bouton(self.canvas, centre, 465, 280, 54, "Jouer", self.fenetre.lancer_partie)
        Bouton(self.canvas, centre, 530, 280, 54, "Paramètres", self.fenetre.afficher_parametres)
        Bouton(self.canvas, centre, 595, 280, 54, "Quitter", self.fenetre.quitter,
               COULEUR_BOUTON_ROUGE, COULEUR_BOUTON_ROUGE_SURVOL)
        texte_ombre(self.canvas, centre, HAUTEUR - 22, "J.B · Q.M  —  NSI 2026-2027",
                    POLICE_TEXTE, COULEUR_TEXTE_DOUX, 1)


class EcranParametres(Ecran):

    def __init__(self, fenetre):
        super().__init__(fenetre)
        centre = LARGEUR // 2
        rectangle_arrondi(self.canvas, centre - 320, 150, centre + 320, 570, 24,
                          fill=COULEUR_PANNEAU, outline=COULEUR_LISERE, width=3)
        texte_ombre(self.canvas, centre, 220, "Paramètres", POLICE_TITRE_ECRAN, COULEUR_LISERE)
        self.canvas.create_line(centre - 180, 262, centre + 180, 262, fill=COULEUR_LISERE, width=2)
        self.canvas.create_text(centre, 360, text="Aucun paramètre pour l'instant.",
                                font=POLICE_TEXTE, fill=COULEUR_TEXTE)
        Bouton(self.canvas, centre, 500, 240, 50, "Retour", self.fenetre.afficher_menu)
