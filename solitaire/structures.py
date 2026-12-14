from .exceptions import FileVideError, PileVideError


class Pile:

    def __init__(self):
        self.__contenu = []

    def est_vide(self):
        return len(self.__contenu) == 0

    def sommet(self):
        if self.est_vide():
            raise PileVideError("La pile est vide.")
        return self.__contenu[-1]

    def taille(self):
        return len(self.__contenu)

    def empiler(self, element):
        self.__contenu.append(element)

    def depiler(self):
        if self.est_vide():
            raise PileVideError("La pile est vide.")
        return self.__contenu.pop()


class File:

    def __init__(self):
        self.__contenu = []

    def est_vide(self):
        return len(self.__contenu) == 0

    def tete(self):
        if self.est_vide():
            raise FileVideError("La file est vide.")
        return self.__contenu[0]

    def taille(self):
        return len(self.__contenu)

    def enfiler(self, element):
        self.__contenu.append(element)

    def defiler(self):
        if self.est_vide():
            raise FileVideError("La file est vide.")
        return self.__contenu.pop(0)
