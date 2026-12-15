from .coups import Coup
from .exceptions import (AnnulationImpossibleError, FileVideError,
                         MouvementInvalideError, PiocheVideError)
from .outils import copie_file, couper, dernier, retirer_dernier, vider_dans
from .paquet import Paquet
from .plateau import Plateau
from .regles import verifier_deplacement_colonne, verifier_fondation
from .structures import Pile


class Partie:

    def __init__(self, graine=None):
        self.plateau = Plateau()
        self.plateau.distribuer(Paquet(graine).melanger())
        self.nb_coups = 0
        self.coups = Pile()

    def est_gagnee(self):
        for fondation in self.plateau.fondations.values():
            if fondation.taille() != 13:
                return False
        return True

    def piocher(self):
        """Pioche trois cartes, ou retourne le talon si la pioche est vide."""
        if self.plateau.pioche.est_vide():
            if self.plateau.talon.est_vide():
                raise PiocheVideError("La pioche est vide.")
            self.recycler_talon()
            return
        nb_cartes = 0
        while nb_cartes < 3 and not self.plateau.pioche.est_vide():
            carte = self.plateau.pioche.depiler()
            if not carte.est_visible():
                carte.retourner()
            self.plateau.talon.enfiler(carte)
            nb_cartes = nb_cartes + 1
        self.enregistrer_coup(Coup("piocher", nb_cartes=nb_cartes))

    def recycler_talon(self):
        if not self.plateau.pioche.est_vide():
            raise MouvementInvalideError("La pioche n'est pas vide.")
        if self.plateau.talon.est_vide():
            raise FileVideError("Le talon est vide.")
        nb_cartes = self.plateau.talon.taille()
        while not self.plateau.talon.est_vide():
            carte = retirer_dernier(self.plateau.talon)
            if carte.est_visible():
                carte.retourner()
            self.plateau.pioche.empiler(carte)
        self.enregistrer_coup(Coup("recycler", nb_cartes=nb_cartes))

    def deplacer(self, origine, destination, nb_cartes=1):
        """Déplace des cartes vers une colonne ou une fondation."""
        if nb_cartes < 1:
            raise MouvementInvalideError("Il faut déplacer au moins une carte.")
        if origine[0] not in ("colonne", "talon"):
            raise MouvementInvalideError("Origine interdite.")
        if destination[0] not in ("colonne", "fondation"):
            raise MouvementInvalideError("Destination interdite.")
        if origine == destination:
            raise MouvementInvalideError("La destination est la même que l'origine.")
        if origine[0] == "talon" and nb_cartes != 1:
            raise MouvementInvalideError("Le talon ne déplace qu'une carte.")
        if destination[0] == "fondation" and nb_cartes != 1:
            raise MouvementInvalideError("Une fondation ne reçoit qu'une carte.")
        source = self._file_zone(origine)
        cible = self._file_zone(destination)
        if nb_cartes > source.taille():
            raise MouvementInvalideError("Pas assez de cartes à déplacer.")

        essai = couper(copie_file(source), nb_cartes)
        dessus = None if cible.est_vide() else dernier(cible)
        if destination[0] == "colonne":
            verifier_deplacement_colonne(essai, dessus)
        else:
            verifier_fondation(essai.tete(), destination[1], dessus)

        morceau = couper(source, nb_cartes)
        vider_dans(morceau, cible)
        retournee = False
        if origine[0] == "colonne":
            retournee = self.plateau.colonnes[origine[1]].retourner_cachee()
        self.enregistrer_coup(Coup("deplacer", nb_cartes=nb_cartes, origine=origine,
                                 destination=destination, retournee=retournee))

    def envoyer_en_fondation(self, origine, couleur_fondation):
        """Envoie la carte du dessus vers une fondation."""
        self.deplacer(origine, ("fondation", couleur_fondation), 1)

    def enregistrer_coup(self, coup):
        """Ajoute un coup à la pile pour pouvoir l'annuler."""
        self.coups.empiler(coup)
        self.nb_coups = self.nb_coups + 1

    def annuler(self):
        """Annule le dernier coup enregistré."""
        if self.coups.est_vide():
            raise AnnulationImpossibleError("Aucun coup à annuler.")
        coup = self.coups.depiler()
        coup.annuler(self.plateau)
        self.nb_coups = self.nb_coups - 1

    def _file_zone(self, zone):
        if zone[0] == "colonne":
            return self.plateau.colonnes[zone[1]].visibles
        if zone[0] == "fondation":
            return self.plateau.fondations[zone[1]]
        if zone[0] == "talon":
            return self.plateau.talon
        raise MouvementInvalideError("Zone inconnue.")
