# Quentin : pense à mettre ici un commentaire qui explique à quoi sert ce fichier
# (les classes Pile et File du TD, utilisées pour toutes les zones de cartes).
# J'ai juste mis la liste interne en privé (avec deux _ devant, voir DICTIONNAIRE [D3])
# pour qu'aucune autre classe ne puisse y toucher, comme le demande le cahier des charges,
# et j'ai ajouté taille(), qui fait partie des méthodes vues en cours.

from .exceptions import FileVideError, PileVideError


class Pile:
    """Classe Pile classique utilisée en classe."""

    def __init__(self):
        # Quentin : pense à mettre une docstring ici pour expliquer cette fonction.
        self.__contenu = []

    def est_vide(self):
        # Quentin : pense à mettre une docstring ici pour expliquer cette fonction.
        return len(self.__contenu) == 0

    def sommet(self):
        # Quentin : pense à mettre une docstring ici pour expliquer cette fonction.
        if self.est_vide():
            raise PileVideError("La pile est vide.")
        return self.__contenu[-1]

    def taille(self):
        """On renvoie le nombre d'éléments de la pile."""
        return len(self.__contenu)

    def empiler(self, element):
        # Quentin : pense à mettre une docstring ici pour expliquer cette fonction.
        self.__contenu.append(element)

    def depiler(self):
        # Quentin : pense à mettre une docstring ici pour expliquer cette fonction.
        if self.est_vide():
            raise PileVideError("La pile est vide.")
        return self.__contenu.pop()


class File:
    """Classe File classique utilisée en classe."""

    def __init__(self):
        # Quentin : pense à mettre une docstring ici pour expliquer cette fonction.
        self.__contenu = []

    def est_vide(self):
        # Quentin : pense à mettre une docstring ici pour expliquer cette fonction.
        return len(self.__contenu) == 0

    def tete(self):
        # Quentin : pense à mettre une docstring ici pour expliquer cette fonction.
        if self.est_vide():
            raise FileVideError("La file est vide.")
        return self.__contenu[0]

    def taille(self):
        """On renvoie le nombre d'éléments de la file."""
        return len(self.__contenu)

    def enfiler(self, element):
        # Quentin : pense à mettre une docstring ici pour expliquer cette fonction.
        self.__contenu.append(element)

    def defiler(self):
        # Quentin : pense à mettre une docstring ici pour expliquer cette fonction.
        if self.est_vide():
            raise FileVideError("La file est vide.")
        return self.__contenu.pop(0)
