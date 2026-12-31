import numpy as np
def boundfunction(x):
    return True
def walldirection(x,v):
    return np.array((1,1))
class line():
    def __init__(self,p0,p1):
        self.p0 = np.array(p0)
        self.p1 = np.array(p1)
        self.dr = self.p1-self.p0
    def direction(self,x,v):
        return self.dr
    def distance(self,x,v):
        x1=x-self.p0
        if x1[0]*self.dr[0]+x1[1]*self.dr[1] < self.dr[0]**2 + self.dr[1]**2 and x1[0]*self.dr[0]+x1[1]*self.dr[1]>0 and x1[0]*v[0]*self.dr[1]+x1[1]*v[1]*self.dr[0]<0:
            return abs(x1[0]*self.dr[1] - x1[1]*self.dr[0])/(np.linalg.norm(self.dr))
        else:
            return 15
class arc:
    def __init__(self,p,r,sa,ea):
        self.p = np.array(p)
        self.dir1= np.array((np.cos(sa),np.sin(sa)))
        self.dir2 = np.array((np.cos(ea),np.sin(ea)))
        self.r = r
    def direction(self,x,v):
        x2 = x-self.p
        return np.array((-x2[1],x2[0]))
    def distance(self,x,v):
        x2 = x - self.p
        if x2[0] * self.dir1[1] - x2[1] * self.dir1[0] < 0 and x2[0] * self.dir2[1] - x2[1] * self.dir2[0] > 0 :
            return abs(np.linalg.norm(x2)-self.r)
        else:
            return 15
linia1 = line((-380,-240),(-380,240))
linia2 = line((-350,-270),(350,-270))
linia3 = line((380,-240),(380,240))
linia4 = line((-350,270),(350,270))
luk1 = arc((350,240),30,0,np.pi/2)
luk2 = arc((350,-240),30,3*np.pi/2,0)
luk3 = arc((-350,-240),30,np.pi,3*np.pi/2)
luk4 = arc((-350,240),30,np.pi/2,np.pi)
geometria = (linia1,linia2,linia3,linia4,luk1,luk2,luk3,luk4)
def walldirection2(x, v):
    for i in geometria:
        if i.distance(x,v)<10.0:
            return i.direction(x,v)
    return False
def borderfunction2(x,v):
    for i in geometria:
        if i.distance(x,v)<10.0:
            return True
    return False