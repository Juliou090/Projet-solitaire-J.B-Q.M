import tkinter as tk

from interface.fenetre import Fenetre


def main():
    racine = tk.Tk()
    Fenetre(racine)
    racine.mainloop()


if __name__ == "__main__":
    main()
