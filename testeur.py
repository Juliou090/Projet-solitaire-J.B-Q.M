from solitaire.carte import Carte
from solitaire.exceptions import CarteCacheeError, FileVideError, PileVideError
from solitaire.structures import File, Pile

p = Pile()
assert p.est_vide()
p.empiler("a")
p.empiler("b")
assert p.sommet() == "b"
assert p.depiler() == "b"
assert p.depiler() == "a"
assert p.est_vide()

f = File()
assert f.est_vide()
f.enfiler("a")
f.enfiler("b")
assert f.tete() == "a"
assert f.defiler() == "a"
assert f.defiler() == "b"
assert f.est_vide()

c = Carte(13, "pique")
assert not c.est_visible()
c.retourner()
assert c.est_visible()
assert c.nom() == "Roi de pique"
assert not c.est_rouge()

try:
    Pile().depiler()
    assert False
except PileVideError:
    pass

try:
    File().defiler()
    assert False
except FileVideError:
    pass

c2 = Carte(1, "coeur")
try:
    c2.nom()
    assert False
except CarteCacheeError:
    pass

print("tests validé")
