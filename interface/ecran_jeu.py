# Dans ce fichier, on fait l'écran de jeu : le plateau, le bandeau du haut avec le
# minuteur, le pied de page, et surtout la souris (prendre, déplacer et poser des cartes).
# Ici on ne vérifie aucune règle nous-mêmes : on demande à la Partie de jouer le coup,
# et si elle lève une exception, on l'attrape et on affiche le message au joueur.

from solitaire.carte import COULEURS
from solitaire.exceptions import CarteCacheeError, SolitaireError
from solitaire.experimental import coup_conseille
from solitaire.outils import copie_file, couper, dernier, retirer_dernier

from .composants import Bouton, Ecran, panneau_regles, rectangle_arrondi, texte_ombre
from .parametres import (COULEUR_BANDEAU, COULEUR_BOUTON_ROUGE,
                         COULEUR_BOUTON_ROUGE_SURVOL, COULEUR_EMPLACEMENT,
                         COULEUR_ERREUR, COULEUR_FOND_MINUTEUR, COULEUR_LISERE,
                         COULEUR_PANNEAU, COULEUR_TEXTE, COULEUR_TEXTE_DOUX,
                         DECALAGE_CACHEE, DECALAGE_PIOCHE, DECALAGE_TALON,
                         DECALAGE_VISIBLE, DUREE_MESSAGE, ECART_COLONNES, HAUTEUR,
                         HAUTEUR_BANDEAU, HAUTEUR_CARTE, HAUTEUR_PIED, LARGEUR,
                         LARGEUR_CARTE, MARGE_GAUCHE, POLICE_BANDEAU,
                         POLICE_MINUTEUR, POLICE_PETIT_BOUTON, POLICE_SYMBOLE,
                         POLICE_TEXTE, POLICE_TITRE_ECRAN, SYMBOLES, Y_COLONNES,
                         Y_LIGNE_HAUT)


def dans_rectangle(x, y, gauche, haut, largeur, hauteur):
    """On regarde si le point (x, y) est dans le rectangle donné.
    C'est notre « zone d'activation » : on s'en sert pour savoir sur quoi la souris se trouve."""
    return gauche <= x <= gauche + largeur and haut <= y <= haut + hauteur


class EcranJeu(Ecran):
    """Notre écran de jeu. Il garde la partie en cours et ce que le joueur tient à la souris."""

    def __init__(self, fenetre, partie):
        """On dessine tout l'écran, on lance le minuteur et on branche la souris."""
        super().__init__(fenetre)
        self.partie = partie
        self.secondes = 0
        self.minuteur = None
        self.minuteur_message = None
        self.texte_minuteur = None
        self.texte_coups = None
        self.texte_pioche = None
        self.texte_message = None
        self.terminee = False
        self.regles_ouvertes = False

        self.origine = None
        self.nb_cartes = 0
        self.souris_x = 0
        self.souris_y = 0
        self.main_x = 0
        self.main_y = 0

        self.dessiner_bandeau()
        self.dessiner_pied()
        self.dessiner_plateau()
        self.minuteur = self.canvas.after(1000, self.avancer_minuteur)

        # On relie les actions de la souris à nos fonctions (voir DICTIONNAIRE [D7]).
        self.canvas.bind("<ButtonPress-1>", self.appuyer)
        self.canvas.bind("<B1-Motion>", self.glisser)
        self.canvas.bind("<ButtonRelease-1>", self.relacher)
        self.canvas.bind("<Double-Button-1>", self.double_clic)
        self.canvas.bind("<Motion>", self.survoler)

    def x_colonne(self, numero):
        """On renvoie la position x (bord gauche) de la colonne numéro `numero`."""
        return MARGE_GAUCHE + numero * ECART_COLONNES

    # ---------- Dessin du bandeau et du pied de page ----------

    def dessiner_bandeau(self):
        """On dessine le bandeau du haut : titre, boutons Annuler et « ? » (règles), minuteur et boutons."""
        self.canvas.create_rectangle(0, 0, LARGEUR, HAUTEUR_BANDEAU, fill=COULEUR_BANDEAU, width=0)
        self.canvas.create_line(0, HAUTEUR_BANDEAU, LARGEUR, HAUTEUR_BANDEAU, fill=COULEUR_LISERE, width=3)
        milieu = HAUTEUR_BANDEAU // 2
        texte_ombre(self.canvas, 28, milieu, "♠ SOLITAIRE ♥", POLICE_BANDEAU, COULEUR_LISERE, 2, anchor="w")
        Bouton(self.canvas, 385, milieu, 120, 36, "↶ Annuler", self.annuler, police=POLICE_PETIT_BOUTON)
        Bouton(self.canvas, 470, milieu, 40, 36, "?", self.ouvrir_regles, police=POLICE_PETIT_BOUTON)
        Bouton(self.canvas, 555, milieu, 100, 36, "Indice", self.demander_indice, police=POLICE_PETIT_BOUTON)
        if self.fenetre.options["minuteur"]:
            centre_minuteur = LARGEUR // 2 + 60
            rectangle_arrondi(self.canvas, centre_minuteur - 75, milieu - 19, centre_minuteur + 75, milieu + 19, 12,
                              fill=COULEUR_FOND_MINUTEUR, outline=COULEUR_LISERE, width=2)
            self.texte_minuteur = self.canvas.create_text(centre_minuteur, milieu, text="⏱ 00:00",
                                                          font=POLICE_MINUTEUR, fill=COULEUR_TEXTE)
        Bouton(self.canvas, LARGEUR - 400, milieu, 170, 36, "Nouvelle partie",
               self.fenetre.lancer_partie, police=POLICE_PETIT_BOUTON)
        Bouton(self.canvas, LARGEUR - 240, milieu, 120, 36, "Menu",
               self.fenetre.afficher_menu, police=POLICE_PETIT_BOUTON)
        Bouton(self.canvas, LARGEUR - 100, milieu, 120, 36, "Quitter", self.fenetre.quitter,
               COULEUR_BOUTON_ROUGE, COULEUR_BOUTON_ROUGE_SURVOL, POLICE_PETIT_BOUTON)

    def dessiner_pied(self):
        """On dessine le pied de page : nombre de coups, zone des messages, cartes de la pioche."""
        haut = HAUTEUR - HAUTEUR_PIED
        milieu = haut + HAUTEUR_PIED // 2
        self.canvas.create_rectangle(0, haut, LARGEUR, HAUTEUR, fill=COULEUR_BANDEAU, width=0)
        self.canvas.create_line(0, haut, LARGEUR, haut, fill=COULEUR_LISERE, width=2)
        self.texte_coups = self.canvas.create_text(28, milieu, text="", anchor="w",
                                                   font=POLICE_TEXTE, fill=COULEUR_TEXTE)
        self.texte_message = self.canvas.create_text(LARGEUR // 2, milieu, text="",
                                                     font=POLICE_TEXTE, fill=COULEUR_TEXTE_DOUX)
        self.texte_pioche = self.canvas.create_text(LARGEUR - 28, milieu, text="", anchor="e",
                                                    font=POLICE_TEXTE, fill=COULEUR_TEXTE)
        self.effacer_message()
        self.mettre_a_jour_pied()

    def mettre_a_jour_pied(self):
        """On remet à jour le nombre de coups et le nombre de cartes dans la pioche."""
        self.canvas.itemconfigure(self.texte_coups, text=f"Coups : {self.partie.nb_coups}")
        nombre = self.partie.plateau.pioche.taille()
        self.canvas.itemconfigure(self.texte_pioche, text=f"Pioche : {nombre} cartes (par {self.partie.nb_pioche})")

    def afficher_message(self, texte, couleur=COULEUR_ERREUR):
        """On affiche un message dans le pied de page, pendant quelques secondes.
        Par défaut c'est un message d'erreur en rouge ; le bouton Indice s'en sert aussi."""
        self.canvas.itemconfigure(self.texte_message, text=texte, fill=couleur)
        if self.minuteur_message is not None:
            self.canvas.after_cancel(self.minuteur_message)
        self.minuteur_message = self.canvas.after(DUREE_MESSAGE, self.effacer_message)

    def effacer_message(self):
        """On remet le texte normal à la place du message d'erreur."""
        self.minuteur_message = None
        self.canvas.itemconfigure(self.texte_message, fill=COULEUR_TEXTE_DOUX,
                                  text="Glisse les cartes avec la souris · double-clic = fondation")

    # ---------- Dessin du plateau ----------

    def dessiner_plateau(self):
        """On efface les cartes et on redessine tout le plateau.
        Les cartes que le joueur tient à la souris ne sont pas dessinées à leur place."""
        self.canvas.delete("plateau")
        self.dessiner_pioche()
        self.dessiner_talon()
        self.dessiner_fondations()
        for numero in range(len(self.partie.plateau.colonnes)):
            self.dessiner_colonne(numero)

    def dessiner_emplacement(self, x, y, symbole=""):
        """On dessine le contour d'une place vide, avec un symbole au milieu si besoin."""
        rectangle_arrondi(self.canvas, x, y, x + LARGEUR_CARTE, y + HAUTEUR_CARTE, 12,
                          fill="", outline=COULEUR_EMPLACEMENT, width=2, tags="plateau")
        if symbole != "":
            self.canvas.create_text(x + LARGEUR_CARTE // 2, y + HAUTEUR_CARTE // 2, text=symbole,
                                    font=POLICE_SYMBOLE, fill=COULEUR_EMPLACEMENT, tags="plateau")

    def dessiner_carte(self, carte, x, y, etiquette="plateau"):
        """On dessine une carte (face ou dos selon son état) avec son coin haut gauche en (x, y).
        L'étiquette nous permet ensuite de retrouver les dessins (voir DICTIONNAIRE [D8])."""
        if carte.est_visible():
            image = self.fenetre.images[carte.nom_image()]
        else:
            image = self.fenetre.images[self.fenetre.options["dos"]]
        self.canvas.create_image(x, y, image=image, anchor="nw", tags=etiquette)

    def dessiner_dos(self, x, y):
        """On dessine le dos d'une carte (pour la pioche et les cartes cachées)."""
        image = self.fenetre.images[self.fenetre.options["dos"]]
        self.canvas.create_image(x, y, image=image, anchor="nw", tags="plateau")

    def dessiner_pioche(self):
        """On dessine la pioche : un petit tas de dos, plus épais quand il reste beaucoup de cartes."""
        x = self.x_colonne(0)
        self.dessiner_emplacement(x, Y_LIGNE_HAUT, "↻")
        nombre = self.partie.plateau.pioche.taille()
        epaisseur = min(3, (nombre + 7) // 8)
        for numero in range(epaisseur):
            self.dessiner_dos(x + numero * DECALAGE_PIOCHE, Y_LIGNE_HAUT + numero * DECALAGE_PIOCHE)

    def nb_cartes_cachees_du_talon(self):
        """On renvoie combien de cartes du talon le joueur tient en main (0 ou 1)."""
        if self.origine == ("talon",):
            return self.nb_cartes
        return 0

    def dessiner_talon(self):
        """On dessine les 3 dernières cartes du talon, un peu décalées.
        Seule la dernière (la plus à droite) peut être jouée."""
        x = self.x_colonne(1)
        self.dessiner_emplacement(x, Y_LIGNE_HAUT)
        talon = copie_file(self.partie.plateau.talon)
        a_dessiner = talon.taille() - self.nb_cartes_cachees_du_talon()
        debut = a_dessiner - 3
        position = 0
        while position < a_dessiner:
            carte = talon.defiler()
            if position >= debut:
                decalage = (position - max(debut, 0)) * DECALAGE_TALON
                self.dessiner_carte(carte, x + decalage, Y_LIGNE_HAUT)
            position = position + 1

    def position_carte_talon(self):
        """On renvoie la position (x, y) de la carte jouable du talon."""
        nombre = min(3, self.partie.plateau.talon.taille())
        return self.x_colonne(1) + (nombre - 1) * DECALAGE_TALON, Y_LIGNE_HAUT

    def dessiner_fondations(self):
        """On dessine les 4 fondations, une par couleur, avec le symbole de la couleur.
        On ne dessine que la carte du dessus. Si le joueur la tient, on dessine celle d'en dessous."""
        for numero in range(len(COULEURS)):
            couleur = COULEURS[numero]
            x = self.x_colonne(3 + numero)
            self.dessiner_emplacement(x, Y_LIGNE_HAUT, SYMBOLES[couleur])
            fondation = copie_file(self.partie.plateau.fondations[couleur])
            if self.origine == ("fondation", couleur):
                retirer_dernier(fondation)
            if not fondation.est_vide():
                self.dessiner_carte(dernier(fondation), x, Y_LIGNE_HAUT)

    def decalage_visible(self, colonne):
        """On calcule l'écart vertical entre deux cartes visibles d'une colonne.
        On le réduit quand la colonne est longue, pour qu'elle ne sorte pas de l'écran."""
        if colonne.nb_visibles() <= 1:
            return DECALAGE_VISIBLE
        place = HAUTEUR - HAUTEUR_PIED - 12 - Y_COLONNES - HAUTEUR_CARTE
        place = place - colonne.nb_cachees() * DECALAGE_CACHEE
        return min(DECALAGE_VISIBLE, place // (colonne.nb_visibles() - 1))

    def y_premiere_visible(self, colonne):
        """On renvoie la position y de la première carte visible d'une colonne."""
        return Y_COLONNES + colonne.nb_cachees() * DECALAGE_CACHEE

    def dessiner_colonne(self, numero):
        """On dessine une colonne : les dos des cartes cachées, puis les cartes visibles."""
        colonne = self.partie.plateau.colonnes[numero]
        x = self.x_colonne(numero)
        self.dessiner_emplacement(x, Y_COLONNES)
        y = Y_COLONNES
        for _ in range(colonne.nb_cachees()):
            self.dessiner_dos(x, y)
            y = y + DECALAGE_CACHEE
        a_dessiner = colonne.nb_visibles()
        if self.origine == ("colonne", numero):
            a_dessiner = a_dessiner - self.nb_cartes
        ecart = self.decalage_visible(colonne)
        visibles = copie_file(colonne.visibles)
        for _ in range(a_dessiner):
            self.dessiner_carte(visibles.defiler(), x, y)
            y = y + ecart

    # ---------- Trouver ce qu'il y a sous la souris ----------

    def trouver_carte(self, x, y):
        """On cherche quelle carte le joueur peut prendre à la position (x, y) :
        la dernière carte du talon, la carte du dessus d'une fondation, ou une carte visible d'une colonne.
        On renvoie (origine, nombre de cartes, x de la carte, y de la carte), ou None.
        Dans une colonne, prendre une carte, c'est aussi prendre toutes celles posées dessus."""
        plateau = self.partie.plateau
        if not plateau.talon.est_vide():
            carte_x, carte_y = self.position_carte_talon()
            if dans_rectangle(x, y, carte_x, carte_y, LARGEUR_CARTE, HAUTEUR_CARTE):
                return ("talon",), 1, carte_x, carte_y

        for numero in range(len(COULEURS)):
            couleur = COULEURS[numero]
            carte_x = self.x_colonne(3 + numero)
            if not plateau.fondations[couleur].est_vide():
                if dans_rectangle(x, y, carte_x, Y_LIGNE_HAUT, LARGEUR_CARTE, HAUTEUR_CARTE):
                    return ("fondation", couleur), 1, carte_x, Y_LIGNE_HAUT

        for numero in range(len(plateau.colonnes)):
            colonne = plateau.colonnes[numero]
            carte_x = self.x_colonne(numero)
            ecart = self.decalage_visible(colonne)
            carte_y = self.y_premiere_visible(colonne)
            trouvee = None
            for position in range(colonne.nb_visibles()):
                y_carte = carte_y + position * ecart
                if dans_rectangle(x, y, carte_x, y_carte, LARGEUR_CARTE, HAUTEUR_CARTE):
                    trouvee = position
            if trouvee is not None:
                nb_cartes = colonne.nb_visibles() - trouvee
                return ("colonne", numero), nb_cartes, carte_x, carte_y + trouvee * ecart
            if colonne.nb_cachees() > 0 and dans_rectangle(x, y, carte_x, Y_COLONNES, LARGEUR_CARTE, carte_y - Y_COLONNES):
                raise CarteCacheeError("Cette carte est face cachée, tu ne peux pas la prendre.")
        return None

    def trouver_destination(self, x, y):
        """On cherche où le joueur lâche ses cartes, à partir du centre de la carte tenue.
        On renvoie une zone ("colonne", numero) ou ("fondation", couleur), ou None."""
        if not self.sur_le_plateau(y):
            return None
        for numero in range(len(self.partie.plateau.colonnes)):
            centre = self.x_colonne(numero) + LARGEUR_CARTE // 2
            if abs(x - centre) <= ECART_COLONNES // 2:
                if y < Y_COLONNES:
                    if numero >= 3:
                        return ("fondation", COULEURS[numero - 3])
                    return None
                return ("colonne", numero)
        return None

    def dans_la_pioche(self, x, y):
        """On regarde si la souris est sur la pioche."""
        return dans_rectangle(x, y, self.x_colonne(0), Y_LIGNE_HAUT, LARGEUR_CARTE, HAUTEUR_CARTE)

    def sur_le_plateau(self, y):
        """On regarde si la souris est entre le bandeau et le pied de page (pas sur un bouton)."""
        return HAUTEUR_BANDEAU < y < HAUTEUR - HAUTEUR_PIED

    # ---------- La souris ----------

    def peut_jouer(self, y):
        """On regarde si le joueur peut toucher aux cartes : la partie n'est pas finie,
        les règles ne sont pas affichées, et la souris est sur le plateau."""
        return not self.terminee and not self.regles_ouvertes and self.sur_le_plateau(y)

    def survoler(self, evenement):
        """Quand la souris passe sur une carte qu'on peut prendre, on affiche une petite main."""
        if not self.peut_jouer(evenement.y):
            return
        try:
            carte = self.trouver_carte(evenement.x, evenement.y)
        except SolitaireError:
            carte = None
        if carte is not None or self.dans_la_pioche(evenement.x, evenement.y):
            self.canvas.configure(cursor="hand2")
        else:
            self.canvas.configure(cursor="")

    def appuyer(self, evenement):
        """Quand le joueur appuie : soit il pioche, soit il prend une ou plusieurs cartes."""
        if not self.peut_jouer(evenement.y):
            return
        if self.dans_la_pioche(evenement.x, evenement.y):
            self.jouer(self.partie.piocher)
            return
        try:
            prise = self.trouver_carte(evenement.x, evenement.y)
        except SolitaireError as erreur:
            self.afficher_message(str(erreur))
            return
        if prise is None:
            return
        self.origine, self.nb_cartes, self.main_x, self.main_y = prise
        self.souris_x = evenement.x
        self.souris_y = evenement.y
        self.dessiner_plateau()
        self.dessiner_main()

    def dessiner_main(self):
        """On dessine les cartes que le joueur tient, avec l'étiquette « main ».
        Comme elles sont dessinées en dernier, elles passent au-dessus de tout le reste."""
        if self.origine[0] == "talon":
            source = self.partie.plateau.talon
            ecart = 0
        elif self.origine[0] == "fondation":
            source = self.partie.plateau.fondations[self.origine[1]]
            ecart = 0
        else:
            colonne = self.partie.plateau.colonnes[self.origine[1]]
            source = colonne.visibles
            ecart = self.decalage_visible(colonne)
        cartes = couper(copie_file(source), self.nb_cartes)
        y = self.main_y
        while not cartes.est_vide():
            self.dessiner_carte(cartes.defiler(), self.main_x, y, "main")
            y = y + ecart

    def glisser(self, evenement):
        """Quand le joueur bouge la souris en gardant le bouton appuyé, les cartes suivent.
        On déplace seulement les dessins de la différence de position (voir DICTIONNAIRE [D9])."""
        if self.origine is None:
            return
        dx = evenement.x - self.souris_x
        dy = evenement.y - self.souris_y
        self.canvas.move("main", dx, dy)
        self.main_x = self.main_x + dx
        self.main_y = self.main_y + dy
        self.souris_x = evenement.x
        self.souris_y = evenement.y

    def relacher(self, evenement):
        """Quand le joueur lâche le bouton, on demande à la partie de faire le déplacement.
        Si le coup est interdit, la partie lève une exception : on affiche le message
        et les cartes reviennent à leur place."""
        if self.origine is None:
            return
        origine = self.origine
        nb_cartes = self.nb_cartes
        centre_x = self.main_x + LARGEUR_CARTE // 2
        centre_y = self.main_y + HAUTEUR_CARTE // 2
        self.origine = None
        self.nb_cartes = 0
        self.canvas.delete("main")
        destination = self.trouver_destination(centre_x, centre_y)
        if destination is None or destination == origine:
            self.dessiner_plateau()
            return
        self.jouer(self.partie.deplacer, origine, destination, nb_cartes)

    def double_clic(self, evenement):
        """Avec un double-clic sur une carte, on essaie de l'envoyer sur sa fondation.
        Sur la pioche, on ne fait rien : le premier clic a déjà pioché."""
        if not self.peut_jouer(evenement.y):
            return
        if self.dans_la_pioche(evenement.x, evenement.y):
            return
        try:
            prise = self.trouver_carte(evenement.x, evenement.y)
        except SolitaireError as erreur:
            self.afficher_message(str(erreur))
            return
        if prise is None:
            return
        origine, nb_cartes, carte_x, carte_y = prise
        if origine[0] == "fondation":
            return
        if nb_cartes != 1:
            self.afficher_message("Seule la dernière carte d'une colonne peut aller en fondation.")
            return
        if origine[0] == "talon":
            carte = dernier(self.partie.plateau.talon)
        else:
            carte = dernier(self.partie.plateau.colonnes[origine[1]].visibles)
        self.jouer(self.partie.envoyer_en_fondation, origine, carte.couleur)

    # ---------- Les actions ----------

    def jouer(self, action, *arguments, auto=True):
        """On fait faire une action à la partie (piocher, déplacer, annuler...).
        C'est le seul endroit où on attrape les exceptions du jeu : comme ça, aucune
        erreur ne fait planter le programme, le joueur voit juste un message (voir DICTIONNAIRE [D6]).
        Si auto est vrai et que toutes les cartes sont visibles, on termine la partie automatiquement."""
        reussi = True
        try:
            action(*arguments)
        except SolitaireError as erreur:
            self.afficher_message(str(erreur))
            reussi = False
        if auto and reussi and self.partie.toutes_cartes_visibles() and not self.partie.est_gagnee():
            self.partie.fin_automatique()
        self.dessiner_plateau()
        self.mettre_a_jour_pied()
        if self.partie.est_gagnee():
            self.afficher_victoire()

    def ouvrir_regles(self):
        """Le bouton « ? » : on affiche les règles par-dessus la partie (le minuteur continue)."""
        if self.regles_ouvertes or self.terminee:
            return
        self.regles_ouvertes = True
        self.canvas.configure(cursor="")
        panneau_regles(self.canvas, "Fermer", self.fermer_regles, "regles")

    def fermer_regles(self):
        """On efface le panneau des règles (tous les dessins qui ont l'étiquette « regles »).
        On attend un dixième de seconde avant de réactiver les cartes : sinon, le même clic
        sur « Fermer » prendrait aussi la carte qui se trouve sous le bouton."""
        self.canvas.delete("regles")
        self.canvas.after(100, self.reactiver_cartes)

    def reactiver_cartes(self):
        """On permet de nouveau au joueur de toucher aux cartes."""
        self.regles_ouvertes = False

    def annuler(self):
        """Le bouton « Annuler » : on annule le dernier coup grâce à la Pile de coups de la partie."""
        if not self.terminee and not self.regles_ouvertes:
            self.jouer(self.partie.annuler, auto=False)

    def demander_indice(self):
        """Le bouton Indice : on demande au solveur un coup possible et on l'écrit dans le pied de page."""
        if self.terminee or self.regles_ouvertes:
            return
        coup = coup_conseille(self.partie)
        if coup is None:
            self.afficher_message("Indice : aucun coup possible.", COULEUR_LISERE)
            return
        if coup[0] == "piocher":
            self.afficher_message("Indice : piocher.", COULEUR_LISERE)
            return
        origine, destination, nb_cartes = coup
        if origine[0] == "talon":
            depart = "du talon"
        elif origine[0] == "fondation":
            depart = "de la fondation " + origine[1]
        else:
            depart = "de la colonne " + str(origine[1] + 1)
        if destination[0] == "fondation":
            arrivee = "vers la fondation " + destination[1]
        else:
            arrivee = "vers la colonne " + str(destination[1] + 1)
        if nb_cartes == 1:
            texte = "Indice : déplacer une carte " + depart + " " + arrivee + "."
        else:
            texte = f"Indice : déplacer {nb_cartes} cartes {depart} {arrivee}."
        self.afficher_message(texte, COULEUR_LISERE)

    def afficher_victoire(self):
        """Quand les 4 fondations sont pleines, on arrête le minuteur et on affiche un panneau de victoire."""
        self.terminee = True
        self.arreter_minuteurs()
        self.canvas.configure(cursor="")
        centre = LARGEUR // 2
        rectangle_arrondi(self.canvas, centre - 300, 220, centre + 300, 500, 24,
                          fill=COULEUR_PANNEAU, outline=COULEUR_LISERE, width=3)
        texte_ombre(self.canvas, centre, 285, "Victoire !", POLICE_TITRE_ECRAN, COULEUR_LISERE)
        minutes = self.secondes // 60
        secondes = self.secondes % 60
        self.canvas.create_text(centre, 360, font=POLICE_TEXTE, fill=COULEUR_TEXTE,
                                text=f"Partie gagnée en {minutes:02d}:{secondes:02d} et {self.partie.nb_coups} coups.")
        Bouton(self.canvas, centre - 110, 440, 190, 46, "Nouvelle partie", self.fenetre.lancer_partie)
        Bouton(self.canvas, centre + 110, 440, 190, 46, "Menu", self.fenetre.afficher_menu)

    # ---------- Le minuteur ----------

    def avancer_minuteur(self):
        """Toutes les secondes, on ajoute une seconde et on met l'affichage à jour (voir DICTIONNAIRE [D10])."""
        self.secondes = self.secondes + 1
        if self.texte_minuteur is not None:
            minutes = self.secondes // 60
            secondes = self.secondes % 60
            self.canvas.itemconfigure(self.texte_minuteur, text=f"⏱ {minutes:02d}:{secondes:02d}")  # voir DICTIONNAIRE [D19]
        self.minuteur = self.canvas.after(1000, self.avancer_minuteur)

    def arreter_minuteurs(self):
        """On arrête le minuteur et le message en attente, pour qu'ils ne tournent plus dans le vide."""
        if self.minuteur is not None:
            self.canvas.after_cancel(self.minuteur)
            self.minuteur = None
        if self.minuteur_message is not None:
            self.canvas.after_cancel(self.minuteur_message)
            self.minuteur_message = None

    def detruire(self):
        """Avant de fermer l'écran, on arrête les minuteurs puis on efface le Canvas."""
        self.arreter_minuteurs()
        super().detruire()
