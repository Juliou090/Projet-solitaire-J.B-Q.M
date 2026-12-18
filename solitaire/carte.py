# Quentin : pense à mettre ici un commentaire qui explique à quoi sert ce fichier
# (la classe Carte : une valeur, une couleur et un état caché/visible).
# J'ai mis l'état en privé (self.__visible, voir DICTIONNAIRE [D3]) : le cahier des
# charges demande qu'il ne soit modifiable que par une méthode, ici retourner().

from .exceptions import CarteCacheeError, CarteInvalideError

COULEURS = ("coeur", "carreau", "trefle", "pique")
COULEURS_ROUGES = ("coeur", "carreau")
NOMS_VALEURS = {1: "As", 11: "Valet", 12: "Dame", 13: "Roi"}


class Carte:
    # Quentin : pense à mettre une docstring ici pour expliquer cette classe.

    def __init__(self, valeur, couleur):
        # Quentin : pense à mettre une docstring ici pour expliquer cette fonction.
        # J'ai ajouté ces deux vérifications pour qu'on ne puisse pas créer une carte impossible.
        if valeur not in range(1, 14):
            raise CarteInvalideError(f"Valeur de carte impossible : {valeur}.")
        if couleur not in COULEURS:
            raise CarteInvalideError(f"Couleur de carte impossible : {couleur}.")
        self.valeur = valeur
        self.couleur = couleur
        self.__visible = False

    def est_visible(self):
        # Quentin : pense à mettre une docstring ici pour expliquer cette fonction.
        return self.__visible

    def retourner(self):
        # Quentin : pense à mettre une docstring ici pour expliquer cette fonction.
        self.__visible = not self.__visible

    def est_rouge(self):
        # Quentin : pense à mettre une docstring ici pour expliquer cette fonction.
        return self.couleur in COULEURS_ROUGES

    def nom(self):
        # Quentin : pense à mettre une docstring ici pour expliquer cette fonction.
        if not self.__visible:
            raise CarteCacheeError("Cette carte est face cachée.")
        valeur = NOMS_VALEURS.get(self.valeur, str(self.valeur))
        return f"{valeur} de {self.couleur}"

    def nom_image(self):
        """On renvoie le nom du fichier image de la carte, sans « .png ».
        Par exemple "roi_pique", "10_carreau" ou "as_coeur" (voir DICTIONNAIRE [D4] pour get)."""
        valeur = NOMS_VALEURS.get(self.valeur, str(self.valeur)).lower()
        return f"{valeur}_{self.couleur}"

    def __repr__(self):
        """On renvoie un texte qui décrit la carte quand on l'affiche avec print
        (pratique pour chercher une erreur, voir DICTIONNAIRE [D5])."""
        if self.__visible:
            etat = "visible"
        else:
            etat = "cachée"
        return f"Carte({self.valeur}, {self.couleur}, {etat})"
