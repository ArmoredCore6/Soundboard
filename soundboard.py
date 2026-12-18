from tkinter import *
from fonctions import scp_450 , g_freddy, slenderman, c_moi,slendytubbies



# creer une premiere fenetre
window = Tk()

# personnaliser fenetre
window.title("Soundboard")
window.geometry("720x480")
window.resizable(False, False) #enlever le fullscreen

window.config(background='#F0DFC7')

#changer l'icone de l'appli
window.iconbitmap('bgbg.ico')


# creation des buttons
SCP450 = Button(window, text="SCP 450",font =("Courrier",20), bg='green', fg='#F0DFC7', command=scp_450, width= 10)

G_freddy = Button(window, text="Golden Freddy",font =("Courrier",20), bg='green', fg='#F0DFC7', command=g_freddy)

slender = Button(window, text="Slenderman",font =("Courrier",20), bg='green', fg='#F0DFC7', command=slenderman)

cmoi = Button(window, text="c'est moi",font =("Courrier",20), bg='green', fg='#F0DFC7', command=c_moi,width=12)

btn = Button(window, text = 'tkt pas',font =("Courrier",20), bg='green', fg='#F0DFC7', command=scp_450,width = 10)

tubbies = Button(window, text= "slendytubbies",font=("Courrier",20),bg='green', fg='#F0DFC7',command=slendytubbies,width=10)

btn7 = Button(window, text="", font=("Courrier", 18), bg='green', fg='#F0DFC7', width=13)

btn8 = Button(window, text="", font=("Courrier", 18), bg='green', fg='#F0DFC7', width=13)

btn9 = Button(window, text="", font=("Courrier", 18), bg='green', fg='#F0DFC7', width=13)

# placement des buttons
SCP450.grid(row=0, column=0, padx=20, pady=20)
G_freddy.grid(row=0, column=1, padx=20, pady=20)
slender.grid(row=1, column=0, padx=20, pady=20)
cmoi.grid(row=1, column=1, padx=20, pady=20)
btn.grid(row=0, column= 2, padx=20,pady=20)
tubbies.grid(row = 1, column=2, padx=20,pady=20)


btn7.grid(row=2, column=0, padx=15, pady=15, sticky="nsew")
btn8.grid(row=2, column=1, padx=15, pady=15, sticky="nsew")
btn9.grid(row=2, column=2, padx=15, pady=15, sticky="nsew")



# equilibrer la grille dans la fenetre
for i in range(3):
    window.grid_columnconfigure(i, weight=1)
    window.grid_rowconfigure(i, weight=1)

    
# afficher
window.mainloop()
