from .exceptions import CarteCacheeError


class Carte:
    def __init__(self, valeur, couleur):
        self.valeur = valeur
        self.couleur = couleur
        # carte face cachee au depart
        self.visible = False

    def est_visible(self):
        return self.visible

    def retourner(self):
        # change l'etat ici
        self.visible = not self.visible

    def est_rouge(self):
        return self.couleur == "coeur" or self.couleur == "carreau"

    def nom(self):
        if not self.visible:
            raise CarteCacheeError("la carte est cachee")

        if self.valeur == 1:
            valeur = "As"
        elif self.valeur == 11:
            valeur = "Valet"
        elif self.valeur == 12:
            valeur = "Dame"
        elif self.valeur == 13:
            valeur = "Roi"
        else:
            valeur = str(self.valeur)

        return valeur + " de " + self.couleur
