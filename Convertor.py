from tkinter import *
from tkinter import filedialog
from tkinter import ttk
from PIL import Image
import sys
import os
path = sys.argv[1]
formats_images = [".jpg", ".png", ".webp", ".ico", ".jfif"]
fen = Tk()
fen.title("Convertor 2.0")
fen.geometry("680x460")
fen.configure(bg="#000000")
title = Label(fen, text="Path to glory", font=("Arial", 40), bg="#000000", fg= "#FEEBE7")
title.pack()
ext_txt = Label(fen, text="", font=("Arial", 20), bg="#000000", fg= "#FEEBE7")
chosed_format = StringVar()
chosed_format.set("Choisissez un format")
open_menu = OptionMenu(fen, chosed_format, *formats_images )
open_menu.pack()
def openfile():
    global open_menu
    global finish
    global path
    ext_txt.pack()
    nom, extension = os.path.splitext(path)
    print(nom, extension)
    try:
        if extension.lower() == ".png":
            file_image = Image.open(path).convert("RGBA")
            fond_blanc = Image.new("RGB", file_image.size, (255,255,255)) 
            fond_blanc.paste(file_image, (0,0), file_image)
            formats_chosed = chosed_format.get()
            name2 = nom + formats_chosed
            fond_blanc.save(name2)
            finish  = Label(fen, text=name2, font=("Arial", 20), bg="#000000", fg= "#FEEBE7")
            finish.place(x=450, y=450)
        else:
            formats_chosed =  chosed_format.get()
            name = nom + formats_chosed
            file_image = Image.open(path).convert("RGB")
            file_image = Image.open(path)
            file_image.save(name)
            finish  = Label(fen, text=name, font=("Arial", 20), bg="#000000", fg= "#7E35E4")
            finish.place(x=68, y=450)
    except Exception as e:
        error  = Label(fen, text="Erreur", font=("Arial", 20), bg="#000000", fg= "#7E3EEC")
        error.place(x=68, y=450)
        
open_button = Button(fen , text="Convertir", font=("Arial", 20), fg="#6D079C", command=openfile)
open_button.place(x=450, y=300)
fen.mainloop()