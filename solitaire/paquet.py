import random

from .carte import COULEURS, Carte
from .structures import File, Pile


class Paquet:

    def __init__(self, graine=None):
        self.__hasard = random.Random(graine)
        self.__cartes = File()
        for couleur in COULEURS:
            for valeur in range(1, 14):
                self.__cartes.enfiler(Carte(valeur, couleur))

    def taille(self):
        return self.__cartes.taille()

    def melanger(self):
        melange = Pile()
        while not self.__cartes.est_vide():
            crans = self.__hasard.randrange(self.__cartes.taille())
            for _ in range(crans):
                self.__cartes.enfiler(self.__cartes.defiler())
            melange.empiler(self.__cartes.defiler())
        return melange
