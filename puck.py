import numpy as np
class puck:
    def __init__(self):
        self.v=np.array((0.0,0.0))
        self.omega=0
        self.x=np.array((0.0,0.0))
        self.mi = 0.3
        self.nu = 0.0000001
        self.thickness = 0.000001
        self.r=1
        self.m=10
    def setvisc(self, lepkosc):
        self.nu = float(lepkosc)
    def setmi(self, tarcie):
        self.mi = float(tarcie)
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
        t = np.array((-n[1], n[0]))
        vn = np.dot(self.v, n)
        vt = np.dot(self.v, t)
        if vn >= 0:
            return

        jn = 2 * self.m * abs(vn)

        u = vt - self.omega * self.r
        jt = -self.m * u / 3
        jmax = self.mi * jn
        jt = max(-jmax, min(jmax, jt))

        self.v = -vn * n + (vt + jt / self.m) * t
        self.omega = self.omega - 2 * jt / (self.m * self.r)

    def ruch(self, borderfunction, walldirection, t=0.025):
        self.x = self.x + self.v * t
        self.liniowy(t)
        if not borderfunction(self.x):
            self.zderzenie(walldirection)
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
        self.m=float(m)
    def setradius(self, r):
        self.r=float(r)