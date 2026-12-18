# Dans ce fichier, on range toutes les exceptions du jeu, demandées par le cahier des charges.
# Toutes les autres héritent de SolitaireError : l'interface n'a donc qu'une seule
# exception à attraper pour afficher n'importe quelle erreur au joueur.


class SolitaireError(Exception):
    """Notre exception « mère » : toutes les erreurs du jeu en héritent."""
    pass


class PileVideError(SolitaireError):
    """On lève cette erreur quand on veut lire ou retirer un élément d'une Pile vide."""
    pass


class FileVideError(SolitaireError):
    """On lève cette erreur quand on veut lire ou retirer un élément d'une File vide."""
    pass


class MouvementInvalideError(SolitaireError):
    """On lève cette erreur quand un déplacement ne respecte pas les règles du jeu."""
    pass


class CarteCacheeError(SolitaireError):
    """On lève cette erreur quand on essaie de jouer une carte face cachée."""
    pass


class CarteInvalideError(SolitaireError):
    """On lève cette erreur quand on essaie de créer une carte qui n'existe pas (valeur ou couleur)."""
    pass


class PiocheVideError(SolitaireError):
    """On lève cette erreur quand on veut piocher alors que la pioche et le talon sont vides."""
    pass


class AnnulationImpossibleError(SolitaireError):
    """On lève cette erreur quand il n'y a plus aucun coup à annuler."""
    pass
