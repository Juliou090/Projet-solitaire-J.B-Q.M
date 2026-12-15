from .structures import File


def copie_file(f):
    copie = File()
    for _ in range(f.taille()):
        element = f.defiler()
        f.enfiler(element)
        copie.enfiler(element)
    return copie
