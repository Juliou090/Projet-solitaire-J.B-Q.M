# Quentin : pense à mettre ici un commentaire qui explique à quoi sert ce fichier
# (la classe Coup, qui garde un coup en mémoire pour pouvoir l'annuler).

from .exceptions import AnnulationImpossibleError
from .outils import couper, retirer_dernier, vider_dans


class Coup:
    """Garde les informations d'un coup pour pouvoir l'annuler.

    Pour un déplacement, une zone est ("colonne", numero),
    ("fondation", couleur) ou ("talon",).
    """

    def __init__(self, genre, nb_cartes=0, origine=None, destination=None,
                 retournee=False):
        # Quentin : pense à mettre une docstring ici pour expliquer cette fonction.
        self.genre = genre
        self.nb_cartes = nb_cartes
        self.origine = origine
        self.destination = destination
        self.retournee = retournee

    def annuler(self, plateau):
        """Remet le plateau dans l'état d'avant le coup."""
        if self.genre == "piocher":
            self._annuler_piocher(plateau)
        elif self.genre == "recycler":
            self._annuler_recycler(plateau)
        elif self.genre == "deplacer":
            self._annuler_deplacement(plateau)
        else:
            raise AnnulationImpossibleError("Type de coup inconnu.")

    def _annuler_piocher(self, plateau):
        # Quentin : pense à mettre une docstring ici pour expliquer cette fonction.
        for _ in range(self.nb_cartes):
            carte = retirer_dernier(plateau.talon)
            if carte.est_visible():
                carte.retourner()
            plateau.pioche.empiler(carte)

    def _annuler_recycler(self, plateau):
        # Quentin : pense à mettre une docstring ici pour expliquer cette fonction.
        for _ in range(self.nb_cartes):
            carte = plateau.pioche.depiler()
            if not carte.est_visible():
                carte.retourner()
            plateau.talon.enfiler(carte)

    def _annuler_deplacement(self, plateau):
        # Quentin : pense à mettre une docstring ici pour expliquer cette fonction.
        origine = self._zone(plateau, self.origine)
        destination = self._zone(plateau, self.destination)

        if self.retournee:
            colonne = plateau.colonnes[self.origine[1]]
            carte = retirer_dernier(colonne.visibles)
            if carte.est_visible():
                carte.retourner()
            colonne.cachees.empiler(carte)

        morceau = couper(destination, self.nb_cartes)
        vider_dans(morceau, origine)

    def _zone(self, plateau, zone):
        # Quentin : pense à mettre une docstring ici pour expliquer cette fonction.
        if zone[0] == "colonne":
            return plateau.colonnes[zone[1]].visibles
        if zone[0] == "fondation":
            return plateau.fondations[zone[1]]
        if zone[0] == "talon":
            return plateau.talon
        raise AnnulationImpossibleError("Zone inconnue.")
