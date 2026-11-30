import numpy as np
weights = (i*0.02 for i in range(100))
def liniowy(v,omega,t=0.025):
    return dv
def obrotowy(v,omega,t=0.025):
    return domega
def vzderzenie(v,omega,t=0.025):
    return newv
def rzderzenie(v,omega,t=0.025):
    return newomega
def boundscheck(x,v,t=0.025):
    start=x
    end= x+v*t
    for i in weights:
        point = (start*i + end*(2-i))
        if (point[0] > A) and (point[0] < B) and (point[1] > C) and (point[1] < D):
            return i*t/2
        return t