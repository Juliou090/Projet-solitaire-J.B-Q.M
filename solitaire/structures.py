from .exceptions import FileVideError, PileVideError


class Pile:
    """
    Classe Pile classique utilisée en classe
    """
    def __init__(self):
        self.contenu = []

    def est_vide(self):
        return len(self.contenu) == 0

    def empiler(self, valeur):
        # on ajoute sur le dessus de la pile
        self.contenu.append(valeur)

    def depiler(self):
        if self.est_vide():
            raise PileVideError("la pile est vide")
        return self.contenu.pop()

    def sommet(self):
        if self.est_vide():
            raise PileVideError("la pile est vide")
        return self.contenu[-1]


class File:
    """
    Classe File classique utilisée en classe
    """
    def __init__(self):
        self.contenu = []

    def est_vide(self):
        return len(self.contenu) == 0

    def enfiler(self, valeur):
        self.contenu.append(valeur)

    def defiler(self):
        # on enleve toujours le premier de la file
        if self.est_vide():
            raise FileVideError("la file est vide")
        return self.contenu.pop(0)

    def tete(self):
        if self.est_vide():
            raise FileVideError("la file est vide")
        return self.contenu[0]
