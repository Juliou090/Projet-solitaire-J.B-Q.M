from .exceptions import CarteCacheeError, CarteInvalideError

COULEURS = ("coeur", "carreau", "trefle", "pique")
COULEURS_ROUGES = ("coeur", "carreau")
NOMS_VALEURS = {1: "As", 11: "Valet", 12: "Dame", 13: "Roi"}


class Carte:

    def __init__(self, valeur, couleur):
        if valeur not in range(1, 14):
            raise CarteInvalideError(f"Valeur de carte impossible : {valeur}.")
        if couleur not in COULEURS:
            raise CarteInvalideError(f"Couleur de carte impossible : {couleur}.")
        self.valeur = valeur
        self.couleur = couleur
        self.__visible = False

    def est_visible(self):
        return self.__visible

    def retourner(self):
        self.__visible = not self.__visible

    def est_rouge(self):
        return self.couleur in COULEURS_ROUGES

    def nom(self):
        if not self.__visible:
            raise CarteCacheeError("Cette carte est face cachée.")
        valeur = NOMS_VALEURS.get(self.valeur, str(self.valeur))
        return f"{valeur} de {self.couleur}"

    def nom_image(self):
        valeur = NOMS_VALEURS.get(self.valeur, str(self.valeur)).lower()
        return f"{valeur}_{self.couleur}"

    def __repr__(self):
        etat = "visible" if self.__visible else "cachée"
        return f"Carte({self.valeur}, {self.couleur}, {etat})"
