from tkinter import *
import sroot
from puck import *
import time
from movement import *
playbutton = False
krazek = puck()
def operacja():
    global playbutton
    global Inic
    if playbutton:
        playbutton = False
        Inic.config(text="Start")
    else:
        playbutton = True
        Inic.config(text="Stop")
def zmiana(label,str):
    label.config(text=str)
root = Tk()
def speedd(event):
    krazek.przyspieszaniex(10)
def speedw(event):
    krazek.przyspieszaniey(10)
root.bind("<d>", speedd)
root.bind("<w>",speedw)
root.bind("<s>" ,krazek.przyspieszaniey(-10))
root.bind("<a>", krazek.przyspieszaniey(-10))
root.title("Ruch")
#Turning off ability for resizing screen
root.resizable(False, False)
#Setting priority for rows and columns
root.grid_rowconfigure(0, weight=1)
root.grid_columnconfigure(0, weight=1)

#Main two parents
Leftframe = Frame(root, width=200, height=600, relief="sunken", bg="#34495E")
Rightframe = Frame(root, width=800, height=600, borderwidth=10, relief="raised", bg="#D5DBDB")

#Not letting other children to transform Left and Right Frame
Leftframe.pack_propagate(False)
Rightframe.pack_propagate(False)

#Placing two parents next to each other
Leftframe.grid(row=0, column=0, sticky="nsew")
Rightframe.grid(row=0, column=1, sticky="nsew")


#------------------------------------------------------LEFT SIDE-------------------------------------------------------#

#Frames for getting data from users
PuckFrame = LabelFrame(Leftframe, text="Krazek", bg="#34495E", fg="white")
PuckFrame.pack(ipadx=10, ipady=10)

SurfaceFrame = LabelFrame(Leftframe, text="Powierzchnia", bg="#34495E", fg="white")
SurfaceFrame.pack(ipadx=10, ipady=10)

#Possible user changes for Puck
Masalabel= Label(PuckFrame, text="Mas", fg="white", bg="#34495E")
Masalabel.pack(pady=5)
Masa = Scale(PuckFrame, orient="horizontal", length=150, bg="#34495E", fg="white", highlightthickness=0,from_=1, to=25)
Masa.config(command=krazek.setmass(m=Masa.get()))
Masa.pack()

Label(PuckFrame, text="Promien", bg="#34495E", fg="white").pack(pady=5)
Scale(PuckFrame, orient="horizontal", length=150, highlightthickness=0, bg="#34495E", fg="white").pack()

#Possible user changes for Surface and walls
Label(SurfaceFrame, text="Tarcie powierzchni", fg="white", bg="#34495E").pack(pady=5)
Scale(SurfaceFrame, orient="horizontal", length=150, bg="#34495E", fg="white", highlightthickness=0).pack()

Label(SurfaceFrame, text="Tarcie scian", fg="white", bg="#34495E").pack(pady=5)
Scale(SurfaceFrame, orient="horizontal", length=150, highlightthickness=0, bg="#34495E", fg="white").pack()


#Frame for showing calculated movement data to user
InfoFrame = Frame(Leftframe, width=150, height=200, relief="sunken", bg="#34495E")

#Not letting children transforming InfoFrame
InfoFrame.pack_propagate(False)

#Setting InfoFrame allways at the bottom
InfoFrame.pack(padx=5, pady=20, side="bottom")

#Creating Labels for showing user all the data
Masanapis = Label(InfoFrame, text="Predkosc: ", bg="#34495E", fg="white")
Masanapis.pack(pady=3)
Pos = Label(InfoFrame, text="Pozycja: ", bg="#34495E", fg="white")
Pos.pack(pady=3)
Speed1 = Label(InfoFrame, text="Predkosc: ", bg="#34495E", fg="white")
Speed1.pack(pady=3)
Speed2 = Label(InfoFrame, text="Predkosc: ", bg="#34495E", fg="white")
Speed2.pack(pady=3)
Label(InfoFrame, text="Predkosc obrotowa: ", bg="#34495E", fg="white").pack(pady=3)
Inic = Button(InfoFrame, text="Start" , bg="#34495E", fg="white",command=operacja)
Inic.pack(pady=3)

def krazekloop():
    root.after(1000, krazekloop)
    global playbutton
    global krazek
    global Speed1
    global Speed2
    if playbutton:
        krazek.ruch(boundfunction,walldirection)
        Speed1.configure(text="Prędkość(x): {}".format(krazek.v[0]))
        Speed2.configure(text="Prędkość(y): {}".format(krazek.v[1]))
        Pos.configure(text="Pozycja: {}".format(krazek.x))
krazekloop()

#------------------------------------------------------RIGHT SIDE-------------------------------------------------------#

root.mainloop()