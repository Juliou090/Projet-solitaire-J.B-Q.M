from .paquet import Paquet
from .plateau import Plateau


class Partie:

    def __init__(self, graine=None):
        self.plateau = Plateau()
        self.plateau.distribuer(Paquet(graine).melanger())
        self.nb_coups = 0

    def est_gagnee(self):
        for fondation in self.plateau.fondations.values():
            if fondation.taille() != 13:
                return False
        return True
