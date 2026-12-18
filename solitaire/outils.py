# Dans ce fichier, on range les fonctions qui travaillent sur une File.
# Une File ne donne accès qu'à sa tête : pour atteindre la dernière carte (celle du
# dessus d'une colonne ou du talon), on fait tourner la File avec defiler/enfiler.
# J'ai fait copie_file, Quentin a fait les autres.

from .exceptions import FileVideError
from .structures import File, Pile


def copie_file(f):
    """On renvoie une copie d'une File, sans abîmer l'originale.
    On défile chaque élément, on le remet au bout de la File et on l'ajoute à la copie.
    On s'en sert surtout pour dessiner une File sans la vider."""
    copie = File()
    for _ in range(f.taille()):
        element = f.defiler()
        f.enfiler(element)
        copie.enfiler(element)
    return copie


def retirer_dernier(f):
    """Retire et renvoie le dernier élément de la file."""
    if f.est_vide():
        raise FileVideError("La file est vide.")
    for _ in range(f.taille() - 1):
        f.enfiler(f.defiler())
    return f.defiler()


def dernier(f):
    """Renvoie le dernier élément de la file sans le retirer."""
    element = retirer_dernier(f)
    f.enfiler(element)
    return element


def couper(f, n):
    """Retire les n derniers éléments d'une file et les renvoie dans une File."""
    if n < 0 or n > f.taille():
        raise ValueError("Nombre de cartes à couper invalide.")
    morceau = File()
    temp = Pile()
    for _ in range(n):
        temp.empiler(retirer_dernier(f))
    while not temp.est_vide():
        morceau.enfiler(temp.depiler())
    return morceau


def vider_dans(source, destination):
    """Vide une File dans une autre File, dans le même ordre."""
    while not source.est_vide():
        destination.enfiler(source.defiler())
