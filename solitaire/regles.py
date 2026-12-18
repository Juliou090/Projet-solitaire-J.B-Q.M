# Dans ce fichier, on range les fonctions qui vérifient les règles du jeu :
# ce qu'on a le droit de poser sur une colonne ou sur une fondation.

from .exceptions import CarteCacheeError, MouvementInvalideError
from .outils import copie_file


def verifier_visible(carte):
    """On vérifie que la carte est visible, sinon on lève CarteCacheeError."""
    if not carte.est_visible():
        raise CarteCacheeError("Cette carte est face cachée.")


def verifier_suite(cartes):
    """On vérifie que les cartes d'une File forment une suite qui descend de 1
    en alternant les couleurs. On lève MouvementInvalideError sinon."""
    if cartes.est_vide():
        raise MouvementInvalideError("Il n'y a aucune carte à déplacer.")
    copie = copie_file(cartes)
    carte = copie.defiler()
    verifier_visible(carte)

    while not copie.est_vide():
        suivante = copie.defiler()
        verifier_visible(suivante)
        if (carte.valeur != suivante.valeur + 1
                or carte.est_rouge() == suivante.est_rouge()):
            raise MouvementInvalideError("La suite de cartes n'est pas valide.")
        carte = suivante


def verifier_pose_colonne(carte, carte_dessus=None):
    """On vérifie qu'une carte peut être posée sur une colonne.
    Si la colonne est vide, seul un Roi est accepté."""
    verifier_visible(carte)
    if carte_dessus is None:
        if carte.valeur != 13:
            raise MouvementInvalideError("Seul un Roi peut aller sur une colonne vide.")
        return
    verifier_visible(carte_dessus)
    if (carte.valeur != carte_dessus.valeur - 1
            or carte.est_rouge() == carte_dessus.est_rouge()):
        raise MouvementInvalideError("Cette carte ne peut pas aller sur cette colonne.")


def verifier_deplacement_colonne(cartes, carte_dessus=None):
    """On vérifie qu'une suite de cartes peut être déplacée vers une colonne."""
    verifier_suite(cartes)
    # car la tete de la File est la carte du bas
    verifier_pose_colonne(cartes.tete(), carte_dessus)


def verifier_fondation(carte, couleur_fondation, carte_dessus=None):
    """On vérifie qu'une carte peut être posée sur une fondation de la couleur donnée."""
    verifier_visible(carte)
    if carte.couleur != couleur_fondation:
        raise MouvementInvalideError("Cette carte n'est pas de la couleur de la fondation.")
    if carte_dessus is None:
        if carte.valeur != 1:
            raise MouvementInvalideError("Il faut commencer une fondation par un As.")
        return
    verifier_visible(carte_dessus)
    if carte_dessus.couleur != couleur_fondation:
        raise MouvementInvalideError("La carte du dessus n'est pas de cette fondation.")
    if carte.valeur != carte_dessus.valeur + 1:
        raise MouvementInvalideError("Cette carte n'est pas la suivante de la fondation.")
