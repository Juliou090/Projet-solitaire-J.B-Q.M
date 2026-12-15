from .carte import COULEURS
from .structures import File, Pile

NOMBRE_COLONNES = 7


class Colonne:

    def __init__(self):
        self.cachees = Pile()
        self.visibles = File()

    def ajouter_cachee(self, carte):
        self.cachees.empiler(carte)

    def ajouter_visible(self, carte):
        if not carte.est_visible():
            carte.retourner()
        self.visibles.enfiler(carte)

    def nb_cachees(self):
        return self.cachees.taille()

    def nb_visibles(self):
        return self.visibles.taille()

    def est_vide(self):
        return self.cachees.est_vide() and self.visibles.est_vide()

    def retourner_cachee(self):
        """Retourne la carte cachée si la partie visible est vide."""
        if not self.visibles.est_vide() or self.cachees.est_vide():
            return False
        self.ajouter_visible(self.cachees.depiler())
        return True


class Plateau:

    def __init__(self):
        self.pioche = Pile()
        self.talon = File()
        self.fondations = {}
        for couleur in COULEURS:
            self.fondations[couleur] = File()
        self.colonnes = []
        for _ in range(NOMBRE_COLONNES):
            self.colonnes.append(Colonne())

    def distribuer(self, paquet_melange):
        for numero in range(NOMBRE_COLONNES):
            colonne = self.colonnes[numero]
            for _ in range(numero):
                colonne.ajouter_cachee(paquet_melange.depiler())
            colonne.ajouter_visible(paquet_melange.depiler())
        while not paquet_melange.est_vide():
            self.pioche.empiler(paquet_melange.depiler())
