# Dans ce fichier, on décrit la classe Carte : une valeur, une couleur et un état
# caché/visible. L'état est en privé (self.__visible) : le cahier des charges demande
# qu'il ne soit modifiable que par une méthode, ici retourner().

from .exceptions import CarteCacheeError, CarteInvalideError

COULEURS = ("coeur", "carreau", "trefle", "pique")
COULEURS_ROUGES = ("coeur", "carreau")
NOMS_VALEURS = {1: "As", 11: "Valet", 12: "Dame", 13: "Roi"}


class Carte:
    """Une carte du jeu : une valeur, une couleur et un état caché ou visible."""

    def __init__(self, valeur, couleur):
        """On crée une carte face cachée, après avoir vérifié la valeur et la couleur."""
        if valeur not in range(1, 14):
            raise CarteInvalideError(f"Valeur de carte impossible : {valeur}.")
        if couleur not in COULEURS:
            raise CarteInvalideError(f"Couleur de carte impossible : {couleur}.")
        self.valeur = valeur
        self.couleur = couleur
        self.__visible = False

    def est_visible(self):
        """On indique si la carte est face visible."""
        return self.__visible

    def retourner(self):
        """On retourne la carte : de cachée à visible, ou l'inverse."""
        self.__visible = not self.__visible

    def est_rouge(self):
        """On indique si la carte est rouge (coeur ou carreau)."""
        return self.couleur in COULEURS_ROUGES

    def nom(self):
        """On renvoie le nom de la carte, si elle est visible."""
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
