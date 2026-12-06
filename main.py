import time
import movement
import matplotlib.pyplot as plt
import numpy as np
import puck
t = time.time()
v=np.array(0,0)
omega=0
x=np.array(0,0)
play = True
def updatebutton():
    while play == True:
        t = time.time()

        time.sleep(time.time()-t)