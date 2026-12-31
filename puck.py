import numpy as np
class puck:
    def __init__(self):
        self.v=np.array((0.0,0.0))
        self.omega=0
        self.x=np.array((0.0,0.0))
        self.weights = (i * 0.02 for i in range(100))
        self.mi = 0
        self.nu = 0.0000001
        self.thickness = 0.000001
        self.r=0.2
        self.m=10
    def setvisc(self, lepkosc):
        self.nu = lepkosc
    def setmi(self, tarcie):
        self.mi = tarcie
    def liniowy(self, t=0.025):
        try:
            dvx=float()
            dvx = self.v[0] *self.nu / self.thickness * np.pi*self.r**2 / self.m
            self.v[0] = self.v[0] - dvx * t
        except:
            self.v[0]=0
        try:
            dvy = self.v[1] * self.nu / self.thickness * np.pi * self.r ** 2 / self.m
            self.v[1] = self.v[1] - dvy * t
        except:
            self.v[1]=0
        domega = np.pi*self.r**2 * self.omega *self.nu /self.m /self.thickness
        self.omega = self.omega - domega*t
    def zderzenie(self, walldirection):
        n = walldirection(self.x, self.v)
        modn= 1/np.linalg.norm(n)
        n=n*modn
        t = np.array((n[1], -n[0]))
        vn = np.dot(self.v, n)
        vpar = n*vn
        vt = np.dot(self.v, t)
        vper = t*vt
        jn = 2 * abs(vt)
        direct=np.sign(vpar[0]*vper[1]-vpar[1]*vper[0])
        u =  vn - direct * self.omega * self.r
        jt = u / 3
        jmax = self.mi * jn
        jt =  direct*min(jmax, abs(jt))

        self.v = (vn + jt) * n - vt * t
        self.omega = self.omega - 2 * jt /self.r

    def boundscheck(self, borderfunction2, t=0.025):
        start = self.x
        end = self.x + self.v * t
        for i in self.weights:
            point = (end * i + start * (2 - i))/2
            if borderfunction2(point,self.v):
                return i * t / 2
        return t
    def ruch(self, borderfunction2,walldirection2, t=0.025):
        self.weights = (i * 0.02 for i in range(100))
        t0 = self.boundscheck(borderfunction2, t)
        t = t - t0
        self.x= self.x + self.v*t0
        self.liniowy(t0)
        if t>0:
            self.zderzenie(walldirection2)
            self.x = self.x + self.v*t
    def przyspieszaniex(self, delta):
        self.v[0] = self.v[0] + delta
    def przyspieszaniey(self, delta):
        self.v[1] = self.v[1] +delta
    def przyspieszanieomega(self,delta):
        self.omega = self.omega + delta
    def predkosc(self):
        return self.v
    def predkoscobr(self):
        return self.omega
    def setmass(self, m):
        self.m=m
    def setradius(self, r):
        self.r=r