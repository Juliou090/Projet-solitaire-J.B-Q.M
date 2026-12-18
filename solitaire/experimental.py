# Fichier expérimental : ici on essaie de savoir si une partie peut être gagnée.
# On utilise la partie elle-même : on joue un coup, on cherche la suite, puis
# on annule le coup avec la Pile de coups de Quentin (partie.annuler()).
# C'est ce qu'on appelle un « retour sur trace » (voir DICTIONNAIRE [D20]).
# Cette recherche peut être longue, donc on l'arrête au bout d'un certain
# nombre de positions : si elle n'a rien trouvé, on considère que la partie
# n'est pas faisable (même si elle l'est peut-être).

from .carte import COULEURS
from .exceptions import SolitaireError
from .outils import copie_file, dernier
from .partie import Partie
from .structures import File, Pile

LIMITE_POSITIONS = 4000
PROFONDEUR_MAX = 400


def texte_pile(p):
    """On fabrique un texte avec les cartes d'une Pile, sans la modifier.
    On dépile tout dans une Pile temporaire, puis on remet tout comme avant."""
    temporaire = Pile()
    texte = ""
    while not p.est_vide():
        carte = p.depiler()
        texte = texte + carte.nom_image() + ","
        temporaire.empiler(carte)
    while not temporaire.est_vide():
        p.empiler(temporaire.depiler())
    return texte


def texte_file(f):
    """On fabrique un texte avec les cartes d'une File, sans la modifier."""
    copie = copie_file(f)
    texte = ""
    while not copie.est_vide():
        texte = texte + copie.defiler().nom_image() + ","
    return texte


class Solveur:
    """On cherche une suite de coups qui gagne la partie.
    Le solveur joue directement sur la partie, puis annule tout ce qu'il a joué :
    à la fin, la partie est remise exactement comme au départ."""

    def __init__(self, partie, limite=LIMITE_POSITIONS):
        self.partie = partie
        self.limite = limite
        self.nb_positions = 0
        self.deja_vues = {}

    def etat(self):
        """On résume la position actuelle en un seul texte.
        On s'en sert pour ne jamais chercher deux fois depuis la même position."""
        plateau = self.partie.plateau
        texte = "P" + texte_pile(plateau.pioche) + "T" + texte_file(plateau.talon)
        for couleur in COULEURS:
            texte = texte + "F" + str(plateau.fondations[couleur].taille())
        for colonne in plateau.colonnes:
            texte = texte + "C" + str(colonne.nb_cachees()) + texte_file(colonne.visibles)
        return texte

    def va_en_fondation(self, carte):
        """On regarde si une carte peut aller sur la fondation de sa couleur."""
        fondation = self.partie.plateau.fondations[carte.couleur]
        return carte.valeur == fondation.taille() + 1

    def va_sur_colonne(self, carte, colonne):
        """On regarde si une carte peut être posée en bas d'une colonne."""
        if colonne.visibles.est_vide():
            return colonne.cachees.est_vide() and carte.valeur == 13
        dessus = dernier(colonne.visibles)
        return carte.valeur == dessus.valeur - 1 and carte.est_rouge() != dessus.est_rouge()

    def est_sans_risque(self, carte):
        """On regarde si envoyer cette carte en fondation ne peut jamais gêner.
        C'est le cas pour les As et les 2, ou quand les cartes de l'autre couleur
        (rouge ou noire) qui pourraient se poser dessus sont déjà en fondation."""
        if carte.valeur <= 2:
            return True
        for couleur in COULEURS:
            fondation = self.partie.plateau.fondations[couleur]
            autre_couleur = (couleur in ("coeur", "carreau")) != carte.est_rouge()
            if autre_couleur and fondation.taille() < carte.valeur - 1:
                return False
        return True

    def coup_sans_risque(self):
        """On cherche un coup vers une fondation qui ne peut jamais être mauvais.
        Si on en trouve un, on le joue sans essayer les autres coups."""
        plateau = self.partie.plateau
        for numero in range(len(plateau.colonnes)):
            colonne = plateau.colonnes[numero]
            if not colonne.visibles.est_vide():
                carte = dernier(colonne.visibles)
                if self.va_en_fondation(carte) and self.est_sans_risque(carte):
                    return (("colonne", numero), ("fondation", carte.couleur), 1)
        if not plateau.talon.est_vide():
            carte = dernier(plateau.talon)
            if self.va_en_fondation(carte) and self.est_sans_risque(carte):
                return (("talon",), ("fondation", carte.couleur), 1)
        return None

    def coups_possibles(self):
        """On fait la liste des coups qui ont un intérêt, dans une File.
        On met d'abord les coups vers les fondations, car ce sont souvent les meilleurs.
        Un coup est un tuple (origine, destination, nombre de cartes)."""
        plateau = self.partie.plateau
        coups = File()
        sur = self.coup_sans_risque()
        if sur is not None:
            coups.enfiler(sur)
            return coups

        for numero in range(len(plateau.colonnes)):
            colonne = plateau.colonnes[numero]
            if not colonne.visibles.est_vide() and self.va_en_fondation(dernier(colonne.visibles)):
                coups.enfiler((("colonne", numero), ("fondation", dernier(colonne.visibles).couleur), 1))
        if not plateau.talon.est_vide() and self.va_en_fondation(dernier(plateau.talon)):
            coups.enfiler((("talon",), ("fondation", dernier(plateau.talon).couleur), 1))

        for numero in range(len(plateau.colonnes)):
            colonne = plateau.colonnes[numero]
            cartes = copie_file(colonne.visibles)
            precedente = None
            position = 0
            while not cartes.est_vide():
                carte = cartes.defiler()
                nb_cartes = colonne.nb_visibles() - position
                if position == 0:
                    utile = colonne.nb_cachees() > 0
                else:
                    utile = self.va_en_fondation(precedente)
                for autre in range(len(plateau.colonnes)):
                    cible = plateau.colonnes[autre]
                    if autre != numero and self.va_sur_colonne(carte, cible):
                        if utile or (position == 0 and not cible.est_vide()):
                            coups.enfiler((("colonne", numero), ("colonne", autre), nb_cartes))
                precedente = carte
                position = position + 1

        if not plateau.talon.est_vide():
            carte = dernier(plateau.talon)
            for autre in range(len(plateau.colonnes)):
                if self.va_sur_colonne(carte, plateau.colonnes[autre]):
                    coups.enfiler((("talon",), ("colonne", autre), 1))

        for couleur in COULEURS:
            fondation = plateau.fondations[couleur]
            if fondation.est_vide():
                continue
            carte = dernier(fondation)
            for autre in range(len(plateau.colonnes)):
                if self.va_sur_colonne(carte, plateau.colonnes[autre]):
                    coups.enfiler((("fondation", couleur), ("colonne", autre), 1))

        if not plateau.pioche.est_vide() or not plateau.talon.est_vide():
            coups.enfiler(("piocher",))
        return coups

    def jouer(self, coup):
        """On joue un coup de la liste sur la partie."""
        if coup[0] == "piocher":
            self.partie.piocher()
        else:
            self.partie.deplacer(coup[0], coup[1], coup[2])

    def chercher(self, profondeur=0):
        """On cherche une victoire à partir de la position actuelle (fonction récursive).
        On renvoie True si on a trouvé une suite de coups gagnante."""
        if self.partie.est_gagnee():
            return True
        if self.nb_positions >= self.limite or profondeur >= PROFONDEUR_MAX:
            return False
        cle = self.etat()
        if cle in self.deja_vues:
            return False
        self.deja_vues[cle] = True
        self.nb_positions = self.nb_positions + 1

        coups = self.coups_possibles()
        while not coups.est_vide():
            coup = coups.defiler()
            try:
                self.jouer(coup)
            except SolitaireError:
                continue
            gagne = self.chercher(profondeur + 1)
            self.partie.annuler()
            if gagne:
                return True
        return False


def est_faisable(graine, nb_pioche=3, limite=LIMITE_POSITIONS):
    """On regarde si la partie créée avec cette graine peut être gagnée,
    en piochant nb_pioche cartes à la fois.
    On travaille sur une partie à part, pour ne pas toucher à celle du joueur."""
    solveur = Solveur(Partie(graine, nb_pioche), limite)
    return solveur.chercher()


def coup_conseille(partie):
    """On renvoie un coup possible pour la partie, ou None s'il n'y en a pas.
    On utilise la même liste de coups que le solveur."""
    coups = Solveur(partie).coups_possibles()
    if coups.est_vide():
        return None
    return coups.defiler()
