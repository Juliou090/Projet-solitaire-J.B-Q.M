from solitaire.carte import Carte
from solitaire.exceptions import (AnnulationImpossibleError, CarteCacheeError,
                                  CarteInvalideError, FileVideError,
                                  MouvementInvalideError, PiocheVideError,
                                  PileVideError, SolitaireError)
from solitaire.outils import copie_file
from solitaire.paquet import Paquet
from solitaire.partie import Partie
from solitaire.plateau import Plateau
from solitaire.regles import (verifier_deplacement_colonne, verifier_fondation,
                               verifier_pose_colonne)
from solitaire.structures import File, Pile


def doit_lever(exception, fonction, *arguments):
    try:
        fonction(*arguments)
    except exception:
        return
    raise AssertionError(f"{exception.__name__} attendue mais pas levée")


def carte_visible(valeur, couleur):
    carte = Carte(valeur, couleur)
    carte.retourner()
    return carte


def partie_vide():
    partie = Partie(1)
    partie.plateau = Plateau()
    return partie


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


def tester_regles():
    as_coeur = carte_visible(1, "coeur")
    huit_pique = carte_visible(8, "pique")
    sept_coeur = carte_visible(7, "coeur")
    six_trefle = carte_visible(6, "trefle")
    cachee = Carte(4, "trefle")

    verifier_fondation(as_coeur, "coeur")
    verifier_fondation(carte_visible(2, "coeur"), "coeur", as_coeur)
    doit_lever(MouvementInvalideError, verifier_fondation, as_coeur, "pique")
    doit_lever(MouvementInvalideError, verifier_fondation, sept_coeur, "coeur")

    verifier_pose_colonne(sept_coeur, huit_pique)
    verifier_pose_colonne(carte_visible(13, "pique"))
    doit_lever(MouvementInvalideError, verifier_pose_colonne,
               sept_coeur, carte_visible(8, "carreau"))
    doit_lever(MouvementInvalideError, verifier_pose_colonne, sept_coeur)
    doit_lever(CarteCacheeError, verifier_pose_colonne, as_coeur, cachee)

    suite = File()
    suite.enfiler(huit_pique)
    suite.enfiler(sept_coeur)
    suite.enfiler(six_trefle)
    verifier_deplacement_colonne(suite, carte_visible(9, "carreau"))


def tester_paquet():
    paquet = Paquet(1)
    assert paquet.taille() == 52
    melange = paquet.melanger()
    assert melange.taille() == 52 and paquet.taille() == 0
    noms = set()
    while not melange.est_vide():
        noms.add(melange.depiler().nom_image())
    assert len(noms) == 52


def tester_copie_file():
    f = File()
    for element in "abc":
        f.enfiler(element)
    copie = copie_file(f)
    assert copie.taille() == 3 and f.taille() == 3
    assert copie.defiler() == "a" and f.tete() == "a"


def tester_distribution():
    plateau = Partie(2).plateau
    assert plateau.pioche.taille() == 24
    assert plateau.talon.est_vide()
    for numero in range(7):
        colonne = plateau.colonnes[numero]
        assert colonne.nb_cachees() == numero
        assert colonne.nb_visibles() == 1
        assert colonne.visibles.tete().est_visible()
        if numero > 0:
            assert not colonne.cachees.sommet().est_visible()
    assert not plateau.pioche.sommet().est_visible()
    for fondation in plateau.fondations.values():
        assert fondation.est_vide()
    assert not Partie(2).est_gagnee()


def tester_actions():
    partie = Partie(1)
    doit_lever(AnnulationImpossibleError, partie.annuler)
    partie.piocher()
    assert partie.plateau.pioche.taille() == 21
    assert partie.plateau.talon.taille() == 3
    partie.annuler()
    assert partie.plateau.pioche.taille() == 24
    assert partie.plateau.talon.est_vide()
    assert partie.nb_coups == 0

    for _ in range(8):
        partie.piocher()
    partie.piocher()
    assert partie.plateau.pioche.taille() == 24
    assert partie.plateau.talon.est_vide()
    partie.annuler()
    assert partie.plateau.pioche.est_vide()
    assert partie.plateau.talon.taille() == 24

    partie = partie_vide()
    source = partie.plateau.colonnes[0]
    source.ajouter_cachee(Carte(4, "coeur"))
    source.ajouter_visible(Carte(8, "pique"))
    source.ajouter_visible(Carte(7, "coeur"))
    destination = partie.plateau.colonnes[1]
    destination.ajouter_visible(Carte(9, "carreau"))
    partie.deplacer(("colonne", 0), ("colonne", 1), 2)
    assert source.cachees.est_vide()
    assert source.visibles.taille() == 1 and source.visibles.tete().valeur == 4
    assert destination.visibles.taille() == 3
    partie.annuler()
    assert source.cachees.taille() == 1 and not source.cachees.sommet().est_visible()
    assert source.visibles.taille() == 2 and destination.visibles.taille() == 1

    partie = partie_vide()
    partie.plateau.talon.enfiler(carte_visible(7, "coeur"))
    partie.plateau.colonnes[0].ajouter_visible(Carte(8, "pique"))
    partie.deplacer(("talon",), ("colonne", 0), 1)
    assert partie.plateau.colonnes[0].visibles.taille() == 2

    partie = partie_vide()
    fondation = partie.plateau.fondations["coeur"]
    fondation.enfiler(carte_visible(1, "coeur"))
    partie.plateau.talon.enfiler(carte_visible(2, "coeur"))
    partie.envoyer_en_fondation(("talon",), "coeur")
    assert fondation.taille() == 2
    assert partie.plateau.talon.est_vide()
    partie.annuler()
    assert fondation.taille() == 1
    assert partie.plateau.talon.taille() == 1

    doit_lever(PiocheVideError, partie_vide().piocher)


def main():
    tester_pile()
    tester_file()
    tester_carte()
    tester_regles()
    tester_paquet()
    tester_copie_file()
    tester_distribution()
    tester_actions()
    print("Tous les tests sont validés.")


if __name__ == "__main__":
    main()
