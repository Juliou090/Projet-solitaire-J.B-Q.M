# Dans ce fichier, on décrit le plateau de jeu et on fait la distribution de départ.
# Comme le demande le cahier des charges :
#   - les cartes cachées (pioche, cartes cachées des colonnes) sont dans des Piles ;
#   - les cartes visibles (talon, cartes visibles des colonnes, fondations) sont dans des Files.

from .carte import COULEURS
from .structures import File, Pile

NOMBRE_COLONNES = 7


class Colonne:
    """Une colonne du plateau : une Pile de cartes cachées et une File de cartes visibles."""

    def __init__(self):
        """On crée une colonne vide."""
        self.cachees = Pile()
        self.visibles = File()

    def ajouter_cachee(self, carte):
        """On pose une carte face cachée sur la colonne."""
        self.cachees.empiler(carte)

    def ajouter_visible(self, carte):
        """On pose une carte face visible en bas de la colonne (on la retourne si besoin)."""
        if not carte.est_visible():
            carte.retourner()
        self.visibles.enfiler(carte)

    def nb_cachees(self):
        """On renvoie le nombre de cartes cachées de la colonne."""
        return self.cachees.taille()

    def nb_visibles(self):
        """On renvoie le nombre de cartes visibles de la colonne."""
        return self.visibles.taille()

    def est_vide(self):
        """On regarde si la colonne n'a plus aucune carte."""
        return self.cachees.est_vide() and self.visibles.est_vide()

    def retourner_cachee(self):
        """Retourne la carte cachée si la partie visible est vide."""
        if not self.visibles.est_vide() or self.cachees.est_vide():
            return False
        self.ajouter_visible(self.cachees.depiler())
        return True


class Plateau:
    """Tout le plateau : la pioche, le talon, les 4 fondations et les 7 colonnes."""

    def __init__(self):
        """On crée un plateau vide. Les fondations sont rangées par couleur dans un
        dictionnaire, et les 7 colonnes dans une liste de Colonne (pas de cartes)."""
        self.pioche = Pile()
        self.talon = File()
        self.fondations = {}
        for couleur in COULEURS:
            self.fondations[couleur] = File()
        self.colonnes = []
        for _ in range(NOMBRE_COLONNES):
            self.colonnes.append(Colonne())

    def distribuer(self, paquet_melange):
        """On distribue le paquet mélangé (une Pile) : la colonne 1 reçoit 1 carte,
        la colonne 2 en reçoit 2... et seule la dernière carte de chaque colonne est visible.
        Les cartes qui restent vont dans la pioche, face cachée."""
        for numero in range(NOMBRE_COLONNES):
            colonne = self.colonnes[numero]
            for _ in range(numero):
                colonne.ajouter_cachee(paquet_melange.depiler())
            colonne.ajouter_visible(paquet_melange.depiler())
        while not paquet_melange.est_vide():
            self.pioche.empiler(paquet_melange.depiler())
