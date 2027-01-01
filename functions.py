import numpy as np
import math
from numpy import sin, cos, pi
import matplotlib.pyplot as plt

def f(theta):
    return (cos(theta), sin(theta))

def g(theta):
    return (cos(theta)+sin(theta), sin(theta) - sin(3*theta)/3)

def K(theta):
    return ((3.5+3*cos(8*theta))*cos(theta), (3.5+3*cos(8*theta))*sin(theta))
#plt.figure()
#I = np.linspace(0,2*pi,100)
#plt.plot(f(t1)[0], f(t1)[1])
#plt.plot(g(t1)[0], g(t1)[1])