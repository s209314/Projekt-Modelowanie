import numpy as np
class puck:
    v=np.array((0,0))
    omega=0
    x=np.array((0,0))
    weights = (i * 0.02 for i in range(100))
    mi = 0
    nu = 0
    thickness = 0.000001
    r=1
    m=10
    def setvisc(lepkosc):
        nu = lepkosc
    def setmi(tarcie):
        mi = tarcie
    def liniowy(t=0.025):
        dv = v *nu / thickness * np.pi*r**2 / m
        domega = np.pi*r**2 * omega *nu /m /thickness
        v = v - dv*t
        omega = omega - domega*t
    def zderzenie(walldirection):
        k = walldirection(x,v)
        modk = 1/np.linalg.norm(k)
        vperp = v-(v*k)*modk
        vperpval = 2*np.linalg.norm(vperp)
        vpar = (v*k)*modk
        if vperpval*mi >= (np.linalg.norm(vpar)-omega*r*abs(vperp[0]*vpar[1] - vperp[1]*vpar[0])/(vperp[0]*vpar[1] - vperp[1]*vpar[0]))*1/3:
            omega = (np.linalg.norm(vpar)*2/3-omega*r*abs(vperp[0]*vpar[1] - vperp[1]*vpar[0])/(vperp[0]*vpar[1] - vperp[1]*vpar[0])*1/3)/r
            v = vpar * omega*r/np.linalg.norm(vpar) -vperp
        else:
            domega = 2*vperpval*mi/r* abs(vperp[0]*vpar[1] - vperp[1]*vpar[0])/(vperp[0]*vpar[1] - vperp[1]*vpar[0])
            dv = vpar * vperpval*mi/np.linalg.norm(vpar)
            v= v-dv
            omega = d + domega

    def boundscheck(borderfunction, t=0.025):
        start = x
        end = x + v * t
        for i in weights:
            point = (start * i + end * (2 - i))
            if borderfunction(point):
                return i * t / 2
            return t
    def ruch(borderfunction, t):
        t0 = boundscheck(borderfunction, t)
        t = t - t0
        x= x + v*t0
        liniowy(t0)
        if t>0:
            zderzenie()
            ruch(t0)
    def przyspieszaniex():
        x[0] = x[0] +10
    def przyspieszaniey():
        x[1] = x[1] +10
    def przyspieszanieomega():
        omega = omega + 1