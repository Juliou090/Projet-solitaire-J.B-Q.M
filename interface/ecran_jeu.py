from solitaire.carte import COULEURS
from solitaire.outils import copie_file

from .composants import Bouton, Ecran, rectangle_arrondi, texte_ombre
from .parametres import (COULEUR_BANDEAU, COULEUR_BOUTON_ROUGE,
                         COULEUR_BOUTON_ROUGE_SURVOL, COULEUR_EMPLACEMENT,
                         COULEUR_FOND_MINUTEUR,
                         COULEUR_LISERE, COULEUR_TEXTE, COULEUR_TEXTE_DOUX,
                         DECALAGE_CACHEE, DECALAGE_PIOCHE, DECALAGE_VISIBLE,
                         ECART_COLONNES, HAUTEUR, HAUTEUR_BANDEAU, HAUTEUR_CARTE,
                         HAUTEUR_PIED, LARGEUR, LARGEUR_CARTE, MARGE_GAUCHE,
                         POLICE_BANDEAU, POLICE_MINUTEUR, POLICE_PETIT_BOUTON,
                         POLICE_SYMBOLE, POLICE_TEXTE, SYMBOLES, Y_COLONNES,
                         Y_LIGNE_HAUT)


class EcranJeu(Ecran):

    def __init__(self, fenetre, partie):
        super().__init__(fenetre)
        self.partie = partie
        self.secondes = 0
        self.minuteur = None
        self.texte_minuteur = None
        self.texte_coups = None
        self.texte_pioche = None
        self.dessiner_bandeau()
        self.dessiner_pied()
        self.dessiner_plateau()
        self.minuteur = self.canvas.after(1000, self.avancer_minuteur)

    def x_colonne(self, numero):
        return MARGE_GAUCHE + numero * ECART_COLONNES

    def dessiner_bandeau(self):
        self.canvas.create_rectangle(0, 0, LARGEUR, HAUTEUR_BANDEAU, fill=COULEUR_BANDEAU, width=0)
        self.canvas.create_line(0, HAUTEUR_BANDEAU, LARGEUR, HAUTEUR_BANDEAU, fill=COULEUR_LISERE, width=3)
        milieu = HAUTEUR_BANDEAU // 2
        texte_ombre(self.canvas, 28, milieu, "♠ SOLITAIRE ♥", POLICE_BANDEAU, COULEUR_LISERE, 2, anchor="w")
        rectangle_arrondi(self.canvas, LARGEUR // 2 - 75, milieu - 19, LARGEUR // 2 + 75, milieu + 19, 12,
                          fill=COULEUR_FOND_MINUTEUR, outline=COULEUR_LISERE, width=2)
        self.texte_minuteur = self.canvas.create_text(LARGEUR // 2, milieu, text="⏱ 00:00",
                                                      font=POLICE_MINUTEUR, fill=COULEUR_TEXTE)
        Bouton(self.canvas, LARGEUR - 400, milieu, 170, 36, "Nouvelle partie",
               self.fenetre.lancer_partie, police=POLICE_PETIT_BOUTON)
        Bouton(self.canvas, LARGEUR - 240, milieu, 120, 36, "Menu",
               self.fenetre.afficher_menu, police=POLICE_PETIT_BOUTON)
        Bouton(self.canvas, LARGEUR - 100, milieu, 120, 36, "Quitter", self.fenetre.quitter,
               COULEUR_BOUTON_ROUGE, COULEUR_BOUTON_ROUGE_SURVOL, POLICE_PETIT_BOUTON)

    def dessiner_pied(self):
        haut = HAUTEUR - HAUTEUR_PIED
        milieu = haut + HAUTEUR_PIED // 2
        self.canvas.create_rectangle(0, haut, LARGEUR, HAUTEUR, fill=COULEUR_BANDEAU, width=0)
        self.canvas.create_line(0, haut, LARGEUR, haut, fill=COULEUR_LISERE, width=2)
        self.texte_coups = self.canvas.create_text(28, milieu, text="", anchor="w",
                                                   font=POLICE_TEXTE, fill=COULEUR_TEXTE)
        self.canvas.create_text(LARGEUR // 2, milieu, text="Mode normal",
                                font=POLICE_TEXTE, fill=COULEUR_TEXTE_DOUX)
        self.texte_pioche = self.canvas.create_text(LARGEUR - 28, milieu, text="", anchor="e",
                                                    font=POLICE_TEXTE, fill=COULEUR_TEXTE)
        self.mettre_a_jour_pied()

    def mettre_a_jour_pied(self):
        self.canvas.itemconfigure(self.texte_coups, text=f"Coups : {self.partie.nb_coups}")
        nombre = self.partie.plateau.pioche.taille()
        self.canvas.itemconfigure(self.texte_pioche, text=f"Pioche : {nombre} cartes")

    def dessiner_plateau(self):
        self.canvas.delete("plateau")
        self.dessiner_pioche()
        self.dessiner_talon()
        self.dessiner_fondations()
        for numero in range(len(self.partie.plateau.colonnes)):
            self.dessiner_colonne(numero)

    def dessiner_emplacement(self, x, y, symbole=""):
        rectangle_arrondi(self.canvas, x, y, x + LARGEUR_CARTE, y + HAUTEUR_CARTE, 12,
                          fill="", outline=COULEUR_EMPLACEMENT, width=2, tags="plateau")
        if symbole != "":
            self.canvas.create_text(x + LARGEUR_CARTE // 2, y + HAUTEUR_CARTE // 2, text=symbole,
                                    font=POLICE_SYMBOLE, fill=COULEUR_EMPLACEMENT, tags="plateau")

    def dessiner_carte(self, carte, x, y):
        if carte.est_visible():
            image = self.fenetre.images[carte.nom_image()]
        else:
            image = self.fenetre.images["dos"]
        self.canvas.create_image(x, y, image=image, anchor="nw", tags="plateau")

    def dessiner_dos(self, x, y):
        self.canvas.create_image(x, y, image=self.fenetre.images["dos"], anchor="nw", tags="plateau")

    def dessiner_pioche(self):
        x = self.x_colonne(0)
        self.dessiner_emplacement(x, Y_LIGNE_HAUT, "↻")
        nombre = self.partie.plateau.pioche.taille()
        epaisseur = min(3, (nombre + 7) // 8)
        for numero in range(epaisseur):
            self.dessiner_dos(x + numero * DECALAGE_PIOCHE, Y_LIGNE_HAUT + numero * DECALAGE_PIOCHE)

    def dessiner_talon(self):
        x = self.x_colonne(1)
        self.dessiner_emplacement(x, Y_LIGNE_HAUT)
        talon = copie_file(self.partie.plateau.talon)
        debut = talon.taille() - 3
        position = 0
        while not talon.est_vide():
            carte = talon.defiler()
            if position >= debut:
                decalage = (position - max(debut, 0)) * 24
                self.dessiner_carte(carte, x + decalage, Y_LIGNE_HAUT)
            position = position + 1

    def dessiner_fondations(self):
        for numero in range(len(COULEURS)):
            couleur = COULEURS[numero]
            x = self.x_colonne(3 + numero)
            self.dessiner_emplacement(x, Y_LIGNE_HAUT, SYMBOLES[couleur])
            fondation = copie_file(self.partie.plateau.fondations[couleur])
            while not fondation.est_vide():
                self.dessiner_carte(fondation.defiler(), x, Y_LIGNE_HAUT)

    def decalage_visible(self, colonne):
        if colonne.nb_visibles() <= 1:
            return DECALAGE_VISIBLE
        place = HAUTEUR - HAUTEUR_PIED - 12 - Y_COLONNES - HAUTEUR_CARTE
        place = place - colonne.nb_cachees() * DECALAGE_CACHEE
        return min(DECALAGE_VISIBLE, place // (colonne.nb_visibles() - 1))

    def dessiner_colonne(self, numero):
        colonne = self.partie.plateau.colonnes[numero]
        x = self.x_colonne(numero)
        self.dessiner_emplacement(x, Y_COLONNES)
        y = Y_COLONNES
        for _ in range(colonne.nb_cachees()):
            self.dessiner_dos(x, y)
            y = y + DECALAGE_CACHEE
        ecart = self.decalage_visible(colonne)
        visibles = copie_file(colonne.visibles)
        while not visibles.est_vide():
            self.dessiner_carte(visibles.defiler(), x, y)
            y = y + ecart

    def avancer_minuteur(self):
        self.secondes = self.secondes + 1
        minutes = self.secondes // 60
        secondes = self.secondes % 60
        self.canvas.itemconfigure(self.texte_minuteur, text=f"⏱ {minutes:02d}:{secondes:02d}")
        self.minuteur = self.canvas.after(1000, self.avancer_minuteur)

    def detruire(self):
        if self.minuteur is not None:
            self.canvas.after_cancel(self.minuteur)
            self.minuteur = None
        super().detruire()
