from tkinter import *
import puck
import time
import movement
playbutton = True
krazek = puck.puck()
root = Tk()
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
Label(PuckFrame, text="Masa", fg="white", bg="#34495E").pack(pady=5)
Masa = Scale(PuckFrame, orient="horizontal", length=150, bg="#34495E", fg="white", highlightthickness=0)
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
Label(InfoFrame, text="Predkosc: ", bg="#34495E", fg="white").pack(pady=3)
Label(InfoFrame, text="Predkosc: ", bg="#34495E", fg="white").pack(pady=3)
Label(InfoFrame, text="Predkosc: ", bg="#34495E", fg="white").pack(pady=3)
Label(InfoFrame, text="Predkosc: ", bg="#34495E", fg="white").pack(pady=3)
Label(InfoFrame, text="Predkosc: ", bg="#34495E", fg="white").pack(pady=3)
Label(InfoFrame, text="Predkosc: ", bg="#34495E", fg="white").pack(pady=3)


#------------------------------------------------------RIGHT SIDE-------------------------------------------------------#

#Creating Canvas
canvas = Canvas(Rightframe, bg="#D5DBDB")
canvas.pack(fill="both", expand=True)

#creating a puck
r1 = canvas.create_oval(10, 10, 50, 50, fill="red")





#------------------------------------------------------FUNCTIONALITY----------------------------------------------------#
while playbutton:
    t = time.time()
    krazek.setmass(Masa.get())
    print(krazek.m)
    time.sleep(t-time.time()+0.025)
    break

#Really basic movement with only possible one button pressed at the same time
def move(event):
    x1, y1, x2, y2 = canvas.coords(r1)
    print(canvas.coords(r1))
    x = 0
    y = 0

    #Checking if puck won't get out from canvas
    if(event.keysym == "Up"):
        if(y1 - 5 > 0):
            y -= 5
    if (event.keysym == "Down"):
        if(y2 + 5 < 580):
            y += 5
    if (event.keysym == "Left"):
        if (x1 - 5 > 0):
            x -= 5
    if (event.keysym == "Right"):
        if(x2 + 5 < 780):
            x += 5
    canvas.move(r1, x, y)


#setting a movement for a puck
root.bind("<KeyPress>", lambda event: move(event))

root.mainloop()