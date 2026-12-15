from .exceptions import FileVideError
from .structures import File, Pile


def copie_file(f):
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
