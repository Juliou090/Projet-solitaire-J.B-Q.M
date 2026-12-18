# Dans ce fichier, on range toutes les constantes de l'interface : tailles, positions,
# couleurs, polices et chemins des images. Comme ça, pour changer l'apparence du jeu,
# il suffit de modifier ce fichier, sans toucher au reste du code.
# Ce sont des constantes (jamais modifiées), pas des variables globales.

from pathlib import Path

# On retrouve le dossier des images à partir de l'emplacement de ce fichier,
# pour que le jeu marche sur n'importe quel PC (voir DICTIONNAIRE [D1]).
DOSSIER_IMAGES = Path(__file__).resolve().parent.parent / "images"
DOSSIER_CARTES = DOSSIER_IMAGES / "cartes"
IMAGE_FOND = DOSSIER_IMAGES / "fond_plateau.png"

TITRE_FENETRE = "Solitaire"
LARGEUR = 1280
HAUTEUR = 720

LARGEUR_CARTE = 130
HAUTEUR_CARTE = 181
ECART_COLONNES = 160
MARGE_GAUCHE = (LARGEUR - 6 * ECART_COLONNES - LARGEUR_CARTE) // 2

HAUTEUR_BANDEAU = 56
HAUTEUR_PIED = 40
Y_LIGNE_HAUT = HAUTEUR_BANDEAU + 18
Y_COLONNES = Y_LIGNE_HAUT + HAUTEUR_CARTE + 24
DECALAGE_CACHEE = 16
DECALAGE_VISIBLE = 32
DECALAGE_PIOCHE = 3
DECALAGE_TALON = 40
DUREE_MESSAGE = 3000

COULEUR_BANDEAU = "#0d241d"
COULEUR_LISERE = "#e2b84f"
COULEUR_TEXTE = "#f3ead3"
COULEUR_TEXTE_DOUX = "#9fbfae"
COULEUR_OMBRE_TEXTE = "#06140f"
COULEUR_PANNEAU = "#102e25"
COULEUR_FOND_MINUTEUR = "#081a14"
COULEUR_BOUTON = "#1f4d3f"
COULEUR_BOUTON_SURVOL = "#2c6b57"
COULEUR_BOUTON_ROUGE = "#9c2f38"
COULEUR_BOUTON_ROUGE_SURVOL = "#c23e48"
COULEUR_EMPLACEMENT = "#a9d1bf"
COULEUR_ERREUR = "#ff9b8f"

POLICE_TITRE = ("Georgia", 64, "bold")
POLICE_SOUS_TITRE = ("Georgia", 16, "italic")
POLICE_TITRE_ECRAN = ("Georgia", 40, "bold")
POLICE_BANDEAU = ("Georgia", 20, "bold")
POLICE_MINUTEUR = ("Consolas", 20, "bold")
POLICE_BOUTON = ("Segoe UI", 14, "bold")
POLICE_PETIT_BOUTON = ("Segoe UI", 11, "bold")
POLICE_TEXTE = ("Segoe UI", 12)
POLICE_SYMBOLE = ("Segoe UI Symbol", 40)

DOS_CARTES = (("dos", "Rouge et or"), ("dos_bleu", "Bleu nuit"), ("dos_noir", "Noir art déco"),
              ("dos_violet", "Violet étoilé"), ("dos_classique", "Classique bleu"), ("dos_cuivre", "Cuivre"))

SYMBOLES = {"coeur": "♥", "carreau": "♦", "trefle": "♣", "pique": "♠"}

TEXTE_REGLES = (
    ("But du jeu", "Ranger les 52 cartes sur les 4 fondations (en haut à droite), "
                   "une par couleur, de l'As au Roi."),
    ("Les colonnes", "Une carte se pose sur une carte juste au-dessus et de couleur opposée "
                     "(rouge sur noir). Seul un Roi va sur une colonne vide. "
                     "On peut déplacer une suite entière."),
    ("La pioche", "Un clic pioche 3 cartes (ou 1, voir les paramètres). Seule celle de droite "
                  "est jouable. Pioche vide : un clic retourne le talon."),
    ("À la souris", "Glisse une carte pour la déplacer : si c'est interdit, elle revient à sa place. "
                    "Double-clic : la carte va sur sa fondation. "
                    "Une carte de fondation peut redescendre dans une colonne."),
    ("Boutons", "Annuler défait le dernier coup. Nouvelle partie redistribue les cartes. "
                "Le bouton ? affiche ces règles pendant la partie."),
)
