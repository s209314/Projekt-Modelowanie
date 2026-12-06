import numpy as np
class puck:
    def __init__(self):
        self.v=np.array((0,0))
        self.omega=0
        self.x=np.array((0,0))
        self.weights = (i * 0.02 for i in range(100))
        self.mi = 0
        self.nu = 0
        self.thickness = 0.000001
        self.r=1
        self.m=10
    def setvisc(self, lepkosc):
        self.nu = lepkosc
    def setmi(self, tarcie):
        self.mi = tarcie
    def liniowy(self, t=0.025):
        self.dv = self.v *self.nu / self.thickness * np.pi*self.r**2 / self.m
        domega = np.pi*self.r**2 * self.omega *self.nu /self.m /self.thickness
        self.v = self.v - self.dv*t
        self.omega = self.omega - domega*t
    def zderzenie(self, walldirection):
        k = walldirection(self.x,self.v)
        modk = 1/np.linalg.norm(k)
        vperp = self.v-(self.v*k)*modk
        vperpval = 2*np.linalg.norm(vperp)
        vpar = (self.v*k)*modk
        direct = abs(vperp[0]*vpar[1] - vperp[1]*vpar[0])/(vperp[0]*vpar[1] - vperp[1]*vpar[0])
        if vperpval*self.mi >= np.linalg.norm(vpar)-self.omega*self.r*direct:
            self.omega = (np.linalg.norm(vpar)*2/3-self.omega*self.r*direct*1/3)/self.r
            self.v = vpar * self.omega*self.r/np.linalg.norm(vpar) -vperp
        else:
            domega = 2*vperpval*self.mi/self.r* abs(vperp[0]*vpar[1] - vperp[1]*vpar[0])/(vperp[0]*vpar[1] - vperp[1]*vpar[0])
            dv = vpar * vperpval*self.mi/np.linalg.norm(vpar)
            self.v= self.v-dv
            self.omega = self.omega + domega

    def boundscheck(self, borderfunction, t=0.025):
        start = self.x
        end = self.x + self.v * t
        for i in self.weights:
            point = (start * i + end * (2 - i))
            if borderfunction(point):
                return i * t / 2
            return t
    def ruch(self, borderfunction, t):
        t0 = self.boundscheck(borderfunction, t)
        t = t - t0
        self.x= self.x + self.v*t0
        self.liniowy(t0)
        if t>0:
            self.zderzenie()
            self.ruch(t0)
    def przyspieszaniex(self):
        self.x[0] = self.x[0] +10
    def przyspieszaniey(self):
        self.x[1] = self.x[1] +10
    def przyspieszanieomega(self):
        self.omega = self.omega + 1
    def predkosc(self):
        return self.v
    def predkoscobr(self):
        return self.omega
    def setmass(self, m):
        self.m=m
    def setradius(self, r):
        self.r=r