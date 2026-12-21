from tkinter import *
import sroot
from puck import *
import time
from movement import *
playbutton = False
krazek = puck()

root = Tk()
root.title("Ruch")
#Turning off ability for resizing screen
root.resizable(False, False)
#Setting priority for rows and columns
root.grid_rowconfigure(0, weight=1)
root.grid_columnconfigure(0, weight=1)

#List for selected right now keys
pressed = set()

#Main two parents
Leftframe = Frame(root, width=200, height=600, relief="sunken", bg="#34495E")
Rightframe = Frame(root, width=800, height=600, borderwidth=10, relief="raised", bg="#D5DBDB")

#Not letting other children to transform Left and Right Frame
Leftframe.pack_propagate(False)
Rightframe.pack_propagate(False)

#Placing two parents next to each other
Leftframe.grid(row=0, column=0, sticky="nsew")
Rightframe.grid(row=0, column=1, sticky="nsew")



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

#Add or removes from list what is currently pressed
def onKeyUp(event):
    pressed.add(event.keysym.lower())

def onKeyDown(event):
    pressed.discard(event.keysym.lower())


def krazekloop():
    root.after(10, krazekloop)
    if playbutton:

        #Bouncing off the walls
        old_x = krazek.x.copy()
        krazek.ruch(boundfunction,walldirection)
        Speed1.configure(text="Prędkość(x): {}".format(round(krazek.v[0], 4)))
        Speed2.configure(text="Prędkość(y): {}".format(round(krazek.v[1], 4)))
        Pos.configure(text="Pozycja: {}".format(np.round(krazek.x, 4)))
        Obrot.configure(text="Predkosc obrotowa: {}".format(np.round(krazek.omega, 4)))

        #Checking if any key is in pressed list and use it
        if "up" in pressed and krazek.x[1] > YMIN + 0.01 :
            krazek.przyspieszaniey(-0.05)
        if "down" in pressed  and krazek.x[1] < YMAX - 0.01:
            krazek.przyspieszaniey(0.05)
        if "left" in pressed  and krazek.x[0] > XMIN + 0.01:
            krazek.przyspieszaniex(-0.05)
        if "right" in pressed and krazek.x[0] < XMAX - 0.01:
            krazek.przyspieszaniex(0.05)
        if "e" in pressed:
            krazek.przyspieszanieomega(-0.05)
        if "q" in pressed:
            krazek.przyspieszanieomega(0.05)
        print(krazek.r )
        canvas.move(r1, *((krazek.x - old_x) * 40))
krazekloop()


#setting a movement for a puck
root.bind("<KeyPress>", onKeyUp)
root.bind("<KeyRelease>", onKeyDown)

#------------------------------------------------------LEFT SIDE-------------------------------------------------------#

#Frames for getting data from users
PuckFrame = LabelFrame(Leftframe, text="Krazek", bg="#34495E", fg="white")
PuckFrame.pack(ipadx=10, ipady=10)

SurfaceFrame = LabelFrame(Leftframe, text="Powierzchnia", bg="#34495E", fg="white")
SurfaceFrame.pack(ipadx=10, ipady=10)

#Possible user changes for Puck
Masalabel= Label(PuckFrame, text="Mas", fg="white", bg="#34495E")
Masalabel.pack(pady=5)
Masa = Scale(PuckFrame, orient="horizontal", length=150, bg="#34495E", fg="white", highlightthickness=0, command=krazek.setmass ,from_=1, to=15)

Masa.pack()

Label(PuckFrame, text="Promien", bg="#34495E", fg="white").pack(pady=5)
Promien = Scale(PuckFrame, orient="horizontal", length=150, highlightthickness=0, bg="#34495E", fg="white", command=krazek.setradius, from_=1, to=15)
Promien.pack()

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

Obrot = Label(InfoFrame, text="Predkosc obrotowa: ", bg="#34495E", fg="white")
Obrot.pack(pady=3)

Inic = Button(InfoFrame, text="Start" , bg="#34495E", fg="white",command=operacja)
Inic.pack(pady=3)



#------------------------------------------------------RIGHT SIDE-------------------------------------------------------#

#Creating Canvas
canvas = Canvas(Rightframe, bg="#D5DBDB", borderwidth=0, highlightthickness=8, highlightbackground="#382B46")
canvas.pack(fill="both", expand=True)

#creating a puck
r1 = canvas.create_oval(10, 10, 50, 50, fill="red")


#while playbutton:
#    t = time.time()
#    krazek.setmass(Masa.get())
#    print(krazek.m)
##    time.sleep(t-time.time()+0.025)
#    break






root.mainloop()