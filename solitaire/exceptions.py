# Quentin : pense à mettre ici un commentaire qui explique à quoi sert ce fichier
# (toutes nos exceptions, demandées par le cahier des charges).
# J'ai ajouté SolitaireError : toutes les autres en héritent, donc l'interface n'a
# qu'une seule exception à attraper pour afficher n'importe quelle erreur au joueur.


class SolitaireError(Exception):
    """Notre exception « mère » : toutes les erreurs du jeu en héritent."""
    pass


class PileVideError(SolitaireError):
    # Quentin : pense à mettre une docstring ici (quand cette erreur est levée).
    pass


class FileVideError(SolitaireError):
    # Quentin : pense à mettre une docstring ici (quand cette erreur est levée).
    pass


class MouvementInvalideError(SolitaireError):
    # Quentin : pense à mettre une docstring ici (quand cette erreur est levée).
    pass


class CarteCacheeError(SolitaireError):
    # Quentin : pense à mettre une docstring ici (quand cette erreur est levée).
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
