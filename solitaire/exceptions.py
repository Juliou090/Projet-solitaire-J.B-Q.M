class SolitaireError(Exception):
    pass


class PileVideError(SolitaireError):
    pass


class FileVideError(SolitaireError):
    pass


class MouvementInvalideError(SolitaireError):
    pass


class CarteCacheeError(SolitaireError):
    pass


class CarteInvalideError(SolitaireError):
    pass


class PiocheVideError(SolitaireError):
    pass


class AnnulationImpossibleError(SolitaireError):
    pass
