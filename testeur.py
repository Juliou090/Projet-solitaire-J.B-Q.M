from solitaire.carte import Carte
from solitaire.exceptions import (CarteCacheeError, CarteInvalideError, FileVideError,
                                  PileVideError, SolitaireError)
from solitaire.structures import File, Pile


def doit_lever(exception, fonction, *arguments):
    try:
        fonction(*arguments)
    except exception:
        return
    raise AssertionError(f"{exception.__name__} attendue mais pas levée")


def tester_pile():
    p = Pile()
    assert p.est_vide() and p.taille() == 0
    p.empiler("a")
    p.empiler("b")
    assert p.taille() == 2
    assert p.sommet() == "b"
    assert p.depiler() == "b"
    assert p.depiler() == "a"
    assert p.est_vide()
    doit_lever(PileVideError, p.depiler)
    doit_lever(PileVideError, p.sommet)
    assert not hasattr(p, "contenu")


def tester_file():
    f = File()
    assert f.est_vide() and f.taille() == 0
    f.enfiler("a")
    f.enfiler("b")
    assert f.taille() == 2
    assert f.tete() == "a"
    assert f.defiler() == "a"
    assert f.defiler() == "b"
    assert f.est_vide()
    doit_lever(FileVideError, f.defiler)
    doit_lever(FileVideError, f.tete)
    assert not hasattr(f, "contenu")


def tester_carte():
    c = Carte(13, "pique")
    assert not c.est_visible()
    doit_lever(CarteCacheeError, c.nom)
    c.retourner()
    assert c.est_visible()
    assert c.nom() == "Roi de pique"
    assert c.nom_image() == "roi_pique"
    assert not c.est_rouge()
    assert Carte(1, "coeur").est_rouge() and Carte(10, "carreau").nom_image() == "10_carreau"
    assert not hasattr(c, "visible")
    doit_lever(CarteInvalideError, Carte, 14, "coeur")
    doit_lever(CarteInvalideError, Carte, 5, "etoile")
    assert issubclass(CarteCacheeError, SolitaireError)


def main():
    tester_pile()
    tester_file()
    tester_carte()
    print("Tous les tests sont validés.")


if __name__ == "__main__":
    main()
