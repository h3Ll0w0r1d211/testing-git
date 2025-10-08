
from tkinter import *
import redirect
def bare_menue(self):
    menubar = Menu(self)

    menu1 = Menu(menubar, tearoff=0)
    menu1.add_command(label="Créer",  )
    menu1.add_command(label="Editer", )
    menu1.add_separator()
    menu1.add_command(label="Quitter", command=self.quit)
    menubar.add_cascade(label="Fichier", menu=menu1)

    menu2 = Menu(menubar, tearoff=0)
    menu2.add_command(label="Couper", )
    menu2.add_command(label="Copier", )
    menu2.add_command(label="Coller", )
    menubar.add_cascade(label="Editer", menu=menu2)

    menu4 = Menu(menubar,tearoff=0)
    menu4.add_command(label="Image")
    menu4.add_command(label="Forme")
    menu4.add_command(label="graphique")
    menubar.add_cascade(label="Insertion", menu=menu4)

    menu3 = Menu(menubar, tearoff=0)
    menu3.add_command(label="A propos", )
    menubar.add_cascade(label="Aide", menu=menu3)


    self.config(menu=menubar)
