from tkinter import *
import pyautogui
import time
import threading
import keyboard
clique = False
delai = 0.1
fen = Tk()
fen.title("Autocliker")
fen.geometry("350x400")
fen.configure(bg="#F0DADA")
texte = Label(fen, text="Autocliker 2.0", font=("Arial", 40), bg="white" , fg="#F0DADA")
texte.pack()
textvar = Label(fen, text= delai, font=("Arial", 40), bg="white" , fg="#F0DADA")
textvar.pack()
def variationplus():
    global delai
    delai = round(delai + 0.1, 1)
    textvar.config(text=delai)
def variationmoins():
    global delai
    delai = round(delai - 0.1, 1)
    if delai < 0:
        delai = 0
    textvar.config(text=delai) 

def back():
    global clique
    clique = True
    t = threading.Thread(target=autoclikker)
    t.daemon = True
    t.start()

def autoclikker():
    global clique
    global delai
    while True:
        if clique:
            pyautogui.click()
            time.sleep(delai)
        if keyboard.is_pressed('f9'):
            clique = False
            time.sleep(0.5)
            désactivé = Label(fen, text="Désactivé", font=("Arial", 40), bg="white" , fg="#F0DADA")
            désactivé.pack()
            print(désactivé)

activatebutton = Button(text="Activer",bg="white", fg="#F0DADA", command=back)
activatebutton.pack()
increasebutton = Button(text="Augmenter",bg="white", fg="#F0DADA", command=variationplus)
increasebutton.pack()
decreasebutton = Button(text="Diminuer", bg="white", fg="#F0DADA", command=variationmoins)
decreasebutton.pack()

fen.mainloop()