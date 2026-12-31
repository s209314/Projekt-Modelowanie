from logging import setLogRecordFactory
from tkinter import *
from puck import *
import time
from movement import *
playbutton = False
krazek = puck()
stralki = [0,0,0,0]
n=[0,0,0,0]
pressed = set()
def onKeyUp(event):
    pressed.add(event.keysym.lower())

def onKeyDown(event):
    pressed.discard(event.keysym.lower())

def stralkireduce(x):
    global stralki
    stralki[x] = stralki[x] -1
def changestralki(x,n=1):
    global stralki
    if 3<stralki[x]+n:
        stralki[x]=3
    else:
        stralki[x]+=n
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
root.bind("<KeyPress>", onKeyUp)
root.bind("<KeyRelease>", onKeyDown)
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
Masalabel= Label(PuckFrame, text="Masa", fg="white", bg="#34495E")
Masalabel.pack(pady=5)
Masa = Scale(PuckFrame, orient="horizontal", length=150, bg="#34495E", fg="white", highlightthickness=0,from_=1, to=25)
Masa.config(command=krazek.setmass(m=Masa.get()))
Masa.pack()

#Possible user changes for Surface and walls
Label(SurfaceFrame, text="Tarcie powierzchni", fg="white", bg="#34495E").pack(pady=5)
Lepkosc = Scale(SurfaceFrame, orient="horizontal", length=150, bg="#34495E", fg="white", highlightthickness=0,from_=0.0000001, to=0.000005
                ,resolution=0.0000001)
Lepkosc.set(0.000001)
Lepkosc.pack()

Label(SurfaceFrame, text="Tarcie scian", fg="white", bg="#34495E").pack(pady=5)
Tarcie = Scale(SurfaceFrame, orient="horizontal", length=150, highlightthickness=0, bg="#34495E", fg="white")
Tarcie.pack()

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
Speed3 = Label(InfoFrame, text="Predkosc obrotowa: ", bg="#34495E", fg="white")
Speed3.pack(pady=3)
Inic = Button(InfoFrame, text="Start" , bg="#34495E", fg="white",command=operacja)
Inic.pack(pady=3)
canvas = Canvas(Rightframe, bg="#D5DBDB")
canvas.pack(fill="both", expand=True)
r1 = canvas.create_oval(380, 275, 400, 295, fill="red")
img = PhotoImage(file="arrow.png")
img = img.subsample(10,10)
img2 = PhotoImage(file="arrow2.png")
img2 = img2.subsample(10,10)
img3 = PhotoImage(file="arrow3.png")
img3 = img3.subsample(10,10)
img4 = PhotoImage(file="arrow4.png")
img4 = img4.subsample(10,10)
img5 = PhotoImage(file="swirlleft.png")
img6 = PhotoImage(file="swirlright.png")
sx1 = canvas.create_image(-179, 285, image=img)
sx2 = canvas.create_image(-217, 285, image=img)
sx3 = canvas.create_image(-255, 285, image=img)
sx4 = canvas.create_image(-150, 314, image=img4)
sx5 = canvas.create_image(-150, 352, image=img4)
sx6 = canvas.create_image(-150, 390, image=img4)
sy1 = canvas.create_image(-150, 256, image=img2)
sy2 = canvas.create_image(-150, 218, image=img2)
sy3 = canvas.create_image(-150, 180, image=img2)
sy4 = canvas.create_image(-121, 285, image=img3)
sy5 = canvas.create_image(-83, 285, image=img3)
sy6 = canvas.create_image(-45, 285, image=img3)
sr = canvas.create_image(-45, 285, image=img6)
sl = canvas.create_image(-45, 285, image=img5)
stralki4 = (sx1,sx2,sx3,sx4,sx5,sx6,sy1,sy2,sy3,sy4,sy5,sy6)
stralki5 = (-38,-76,-114,5,5,5,5,5,5,19,57,95)
stralki6 = (0,0,0,15,53,91,-43,-81,-119,0,0,0)
canvas.create_arc(10,10,100,100,start=90,extent=90,style="arc")
canvas.create_arc(10,470,100,560,start=180,extent=90,style="arc")
canvas.create_arc(680,470,770,560,start=270,extent=90,style="arc")
canvas.create_arc(680,10,770,100,start=0,extent=90,style="arc")
canvas.create_line(10,50,10,520)
canvas.create_line(50,10,730,10)
canvas.create_line(770,50,770,520)
canvas.create_line(50,560,730,560)
def speedd(event):
    krazek.przyspieszaniex(10)
    changestralki(0)
    n[0]=0
def speedw(event):
    krazek.przyspieszaniey(10)
    changestralki(1)
    n[1] = 0
def speeds(event):
    krazek.przyspieszaniey(-10)
    changestralki(2)
    n[2] = 0
def speeda(event):
    krazek.przyspieszaniex(-10)
    changestralki(3)
    n[3] = 0
def speedk(event):
    krazek.przyspieszanieomega(5)
def speedl(event):
    krazek.przyspieszanieomega(-5)
root.bind("<d>", speedd)
root.bind("<w>",speedw)
root.bind("<s>" ,speeds)
root.bind("<a>", speeda)
def krazekloop():
    root.after(25, krazekloop)
    global playbutton
    global krazek
    global stralki
    global n
    if playbutton:
        krazek.ruch(borderfunction2,walldirection2)
        Speed1.configure(text="Prędkość(x): {}".format(round(krazek.v[0],4)))
        Speed2.configure(text="Prędkość(y): {}".format(round(krazek.v[1],4)))
        Speed3.config(text="Prędkość obrotowa: {}".format(round(krazek.omega,4)))
        Pos.configure(text="Pozycja: {} , {}".format(round(krazek.x[0],4),round(krazek.x[1],4)))
        canvas.moveto(r1, krazek.x[0]+380, -krazek.x[1]+275)
        krazek.setmass(Masa.get())
        krazek.setvisc(Lepkosc.get())
        krazek.setmi(Tarcie.get())
        for i in range(4):
            n[i]+=1
            if n[i] == 40:
                n[i] = 0
                if not stralki[i]==0:
                    stralki[i] = stralki[i] - 1
                    canvas.move(stralki4[i*3+stralki[i]],round(-krazek.x[0],1)-540,round(krazek.x[1],1))
        for i in range(4):
            for j in range(stralki[i]):
                canvas.moveto(stralki4[i*3+j], krazek.x[0]+380+stralki5[i*3+j], -krazek.x[1]+280+stralki6[i*3+j])
        if "up" in pressed:
            krazek.przyspieszaniey(10)
            changestralki(1)
            n[1] = 0
        if "right" in pressed:
            krazek.przyspieszaniex(10)
            changestralki(0)
            n[0] = 0
        if "down" in pressed:
            krazek.przyspieszaniey(-10)
            changestralki(2)
            n[2] = 0
        if "left" in pressed:
            krazek.przyspieszaniex(-10)
            changestralki(3)
            n[3] = 0
        if "e" in pressed:
            krazek.przyspieszanieomega(-0.05)
        if "q" in pressed:
            krazek.przyspieszanieomega(0.05)
        if krazek.omega > 0:
            canvas.moveto(sr, krazek.x[0]+380, -krazek.x[1]+275)
            canvas.moveto(sl, -100, - 265)
        if krazek.omega < 0:
            canvas.moveto(sl, krazek.x[0] + 380, -krazek.x[1] + 275)
            canvas.moveto(sr, -100, - 265)
        if krazek.omega == 0:
            canvas.moveto(sr, -100, - 265)
            canvas.moveto(sl, -100, - 265)
krazekloop()


#------------------------------------------------------RIGHT SIDE-------------------------------------------------------#

root.mainloop()