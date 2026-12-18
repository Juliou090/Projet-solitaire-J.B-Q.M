# Dans ce fichier, il y a la classe Partie : c'est elle que l'interface appelle pour jouer.
# J'ai fait la création de la partie et est_gagnee(), Quentin a fait toutes les actions
# (piocher, déplacer, annuler avec la Pile de coups).

from .coups import Coup
from .exceptions import (AnnulationImpossibleError, FileVideError,
                         MouvementInvalideError, PiocheVideError)
from .outils import copie_file, couper, dernier, retirer_dernier, vider_dans
from .paquet import Paquet
from .plateau import Plateau
from .regles import verifier_deplacement_colonne, verifier_fondation
from .structures import Pile


class Partie:
    """Une partie de solitaire : le plateau, le nombre de coups et la Pile des coups joués."""

    def __init__(self, graine=None, nb_pioche=3):
        """On crée un plateau, on mélange un paquet et on distribue les cartes.
        nb_pioche est le nombre de cartes piochées à chaque fois : 3 selon le cahier
        des charges, ou 1 si le joueur choisit le mode facile dans les paramètres."""
        self.plateau = Plateau()
        self.plateau.distribuer(Paquet(graine).melanger())
        self.nb_coups = 0
        self.coups = Pile()
        self.nb_pioche = nb_pioche

    def est_gagnee(self):
        """On regarde si la partie est gagnée : les 4 fondations doivent avoir 13 cartes."""
        for fondation in self.plateau.fondations.values():
            if fondation.taille() != 13:
                return False
        return True

    def toutes_cartes_visibles(self):
        """On regarde si aucune carte n'est cachée : la pioche est vide et les colonnes
        n'ont plus de cartes cachées."""
        if not self.plateau.pioche.est_vide():
            return False
        for colonne in self.plateau.colonnes:
            if colonne.nb_cachees() != 0:
                return False
        return True

    def fin_automatique(self):
        """Quand toutes les cartes sont visibles, on envoie automatiquement celles qui
        peuvent aller sur leur fondation. On renvoie le nombre de cartes envoyées."""
        if not self.toutes_cartes_visibles():
            return 0
        nb_envoyees = 0
        while not self.est_gagnee():
            coup = self._coup_vers_fondation()
            if coup is None:
                break
            self.envoyer_en_fondation(coup[0], coup[1])
            nb_envoyees = nb_envoyees + 1
        return nb_envoyees

    def _coup_vers_fondation(self):
        """On cherche la première carte visible qui peut aller sur sa fondation."""
        for numero in range(len(self.plateau.colonnes)):
            colonne = self.plateau.colonnes[numero]
            if not colonne.visibles.est_vide():
                carte = dernier(colonne.visibles)
                if carte.valeur == self.plateau.fondations[carte.couleur].taille() + 1:
                    return ("colonne", numero), carte.couleur
        if not self.plateau.talon.est_vide():
            carte = dernier(self.plateau.talon)
            if carte.valeur == self.plateau.fondations[carte.couleur].taille() + 1:
                return ("talon",), carte.couleur
        return None

    def piocher(self):
        """Pioche trois cartes, ou retourne le talon si la pioche est vide."""
        if self.plateau.pioche.est_vide():
            if self.plateau.talon.est_vide():
                raise PiocheVideError("La pioche est vide.")
            self.recycler_talon()
            return
        nb_cartes = 0
        # On utilise self.nb_pioche pour gérer le mode « 1 carte ».
        while nb_cartes < self.nb_pioche and not self.plateau.pioche.est_vide():
            carte = self.plateau.pioche.depiler()
            if not carte.est_visible():
                carte.retourner()
            self.plateau.talon.enfiler(carte)
            nb_cartes = nb_cartes + 1
        self.enregistrer_coup(Coup("piocher", nb_cartes=nb_cartes))

    def recycler_talon(self):
        """On retourne le talon dans la pioche, face cachée."""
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
        if origine[0] not in ("colonne", "talon", "fondation"):
            raise MouvementInvalideError("Origine interdite.")
        # On peut aussi redescendre une carte d'une fondation dans une colonne
        # (une seule carte, et seulement vers une colonne).
        if origine[0] == "fondation" and (nb_cartes != 1 or destination[0] != "colonne"):
            raise MouvementInvalideError("Une carte de fondation ne peut aller que dans une colonne.")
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
        dessus = None if cible.est_vide() else dernier(cible)  # voir DICTIONNAIRE [D14]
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
        """On renvoie la File de la zone demandée (colonne, fondation ou talon)."""
        if zone[0] == "colonne":
            return self.plateau.colonnes[zone[1]].visibles
        if zone[0] == "fondation":
            return self.plateau.fondations[zone[1]]
        if zone[0] == "talon":
            return self.plateau.talon
        raise MouvementInvalideError("Zone inconnue.")
