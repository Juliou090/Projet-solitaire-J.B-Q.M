# Dans ce fichier, on lance le jeu. Il n'y a rien d'autre ici :
# toute la logique est dans solitaire/ et tout l'affichage dans interface/.
# Pour jouer : py main.py

import tkinter as tk

from interface.fenetre import Fenetre


def main():
    """On crée la fenêtre Tkinter, on y met le jeu et on lance la boucle de Tkinter."""
    racine = tk.Tk()
    Fenetre(racine)
    racine.mainloop()


# On lance main() seulement si on exécute ce fichier directement (voir DICTIONNAIRE [D2]).
if __name__ == "__main__":
    main()
