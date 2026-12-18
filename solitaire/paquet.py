# Dans ce fichier, on crée le paquet de 52 cartes et on le mélange.
# On n'utilise aucune liste : les cartes sont dans une File, et le paquet
# mélangé est rendu dans une Pile (comme ça, on distribue en dépilant).

import random

from .carte import COULEURS, Carte
from .structures import File, Pile


class Paquet:
    """Notre paquet de 52 cartes, toutes face cachée au départ."""

    def __init__(self, graine=None):
        """On crée les 52 cartes, couleur par couleur, de l'As au Roi.
        La graine permet de retrouver le même mélange (voir DICTIONNAIRE [D12])."""
        self.__hasard = random.Random(graine)
        self.__cartes = File()
        for couleur in COULEURS:
            for valeur in range(1, 14):
                self.__cartes.enfiler(Carte(valeur, couleur))

    def taille(self):
        """On renvoie le nombre de cartes qui restent dans le paquet."""
        return self.__cartes.taille()

    def melanger(self):
        """On mélange le paquet et on le renvoie dans une Pile.
        Pour choisir une carte au hasard dans la File, on la fait tourner d'un nombre
        de crans au hasard (on défile puis on réenfile), puis on prend la carte de tête.
        On recommence jusqu'à ce que la File soit vide."""
        melange = Pile()
        while not self.__cartes.est_vide():
            crans = self.__hasard.randrange(self.__cartes.taille())
            for _ in range(crans):
                self.__cartes.enfiler(self.__cartes.defiler())
            melange.empiler(self.__cartes.defiler())
        return melange
