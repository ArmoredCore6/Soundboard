from tkinter import *
import fonctions  # importation des sons dans le code principal
import os
import sys

# Fonction pour obtenir le chemin absolu des ressources, compatible avec PyInstaller
def resource_path(relative_path: str) -> str:
    base_path = getattr(sys, "_MEIPASS", os.path.abspath("."))
    return os.path.join(base_path, relative_path)


# creer une premiere fenetre
window = Tk()

# personnaliser fenetre
window.title("Soundboard")
window.geometry("720x480")
window.resizable(False, False) #enlever le fullscreen
window.config(background='#F0DFC7')

# Icône sécurisée pour PyInstaller
icon_path = resource_path("bgbg.ico")
if os.path.exists(icon_path):
    window.iconbitmap(icon_path)


# creation des buttons
SCP450 = Button(window, text="SCP 450",font =("Courrier",20), bg='green', fg='#F0DFC7', command=fonctions.scp450, width= 10)

G_freddy = Button(window, text="Golden Freddy",font =("Courrier",20), bg='green', fg='#F0DFC7', command=fonctions.g_freddy)

slender = Button(window, text="Slenderman",font =("Courrier",20), bg='green', fg='#F0DFC7', command=fonctions.slenderman)

cmoi = Button(window, text="c'est moi",font =("Courrier",20), bg='green', fg='#F0DFC7', command=fonctions.c_moi,width=12)

flightreacts = Button(window, text = 'flight screams',font =("Courrier",20), bg='green', fg='#F0DFC7', command=fonctions.flightreacts,width = 10)
 
tubbies = Button(window, text= "slendytubbies",font=("Courrier",20),bg='green', fg='#F0DFC7',command=fonctions.slendytubbies,width=10)

cave = Button(window, text="Minecraft Cave", font=("Courrier", 18), bg='green', fg='#F0DFC7',command=fonctions.Minecraft_cave,width=12)

metal_pipe = Button(window, text="Metal Pipe", font=("Courrier", 18), bg='green', fg='#F0DFC7', command=fonctions.metal_pipe, width=14)

btn_flashbang = Button(window, text="Flashbang", font=("Courrier", 18), bg='green', fg='#F0DFC7', command=fonctions.flashbang, width=12)

# placement des buttons
SCP450.grid(row=0, column=0, padx=20, pady=20)
G_freddy.grid(row=0, column=1, padx=20, pady=20)
slender.grid(row=1, column=0, padx=20, pady=20)

cmoi.grid(row=1, column=1, padx=20, pady=20)
flightreacts.grid(row=0, column= 2, padx=20,pady=20)
tubbies.grid(row = 1, column=2, padx=20,pady=20)

cave.grid(row=2, column=0, padx=20, pady=20)
metal_pipe.grid(row=2, column=1, padx=20, pady=20)
btn_flashbang.grid(row=2, column=2, padx=20, pady=20)

    
# afficher
window.mainloop()