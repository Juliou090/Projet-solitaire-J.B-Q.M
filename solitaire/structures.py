# Dans ce fichier, on range les classes Pile et File du TD, utilisées pour toutes
# les zones de cartes du plateau. La liste interne est en privé (deux _ devant)
# pour qu'aucune autre classe ne puisse y toucher, comme le demande le cahier des charges.
# On a ajouté taille(), qui fait partie des méthodes vues en cours.

from .exceptions import FileVideError, PileVideError


class Pile:
    """Classe Pile classique utilisée en classe."""

    def __init__(self):
        """On crée une pile vide."""
        self.__contenu = []

    def est_vide(self):
        """On regarde si la pile est vide."""
        return len(self.__contenu) == 0

    def sommet(self):
        """On renvoie le sommet de la pile sans le retirer."""
        if self.est_vide():
            raise PileVideError("La pile est vide.")
        return self.__contenu[-1]

    def taille(self):
        """On renvoie le nombre d'éléments de la pile."""
        return len(self.__contenu)

    def empiler(self, element):
        """On ajoute un élément au sommet de la pile."""
        self.__contenu.append(element)

    def depiler(self):
        """On retire et renvoie le sommet de la pile."""
        if self.est_vide():
            raise PileVideError("La pile est vide.")
        return self.__contenu.pop()


class File:
    """Classe File classique utilisée en classe."""

    def __init__(self):
        """On crée une file vide."""
        self.__contenu = []

    def est_vide(self):
        """On regarde si la file est vide."""
        return len(self.__contenu) == 0

    def tete(self):
        """On renvoie la tête de la file sans la retirer."""
        if self.est_vide():
            raise FileVideError("La file est vide.")
        return self.__contenu[0]

    def taille(self):
        """On renvoie le nombre d'éléments de la file."""
        return len(self.__contenu)

    def enfiler(self, element):
        """On ajoute un élément à la fin de la file."""
        self.__contenu.append(element)

    def defiler(self):
        """On retire et renvoie la tête de la file."""
        if self.est_vide():
            raise FileVideError("La file est vide.")
        return self.__contenu.pop(0)
