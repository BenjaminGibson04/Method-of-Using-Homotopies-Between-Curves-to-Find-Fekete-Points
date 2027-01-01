import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import PillowWriter
from numpy import pi
import functions
import Homotopy_Method


fig = plt.figure()
plt.xlim(-2,2)
plt.ylim(-2,2)
plt.xlabel("x")
plt.ylabel("y")
plt.grid(True)
plt.title(r"Homotopy of Fekete points from $C\to \partial\Omega$")

curves, = plt.plot([], [])
pts, = plt.plot([], [], '*', markersize=7)

angles = Homotopy_Method.Homotopy_Method(functions.f,functions.g,10,5)

theta = np.linspace(0,2*pi, 200)
writer = PillowWriter(fps = 20)
with writer.saving(fig, "Fekete_Configuration.gif", 150):    

    #Set the first frame
    x = Homotopy_Method.H(functions.f(theta), functions.g(theta), 0)[0]
    y = Homotopy_Method.H(functions.f(theta), functions.g(theta), 0)[1]
    
    curves.set_data(x,y) #Frame for Homotopy between the two curves f and g
  
    u = Homotopy_Method.H(functions.f(angles[:,0]), functions.g(angles[:,0]), 0)[0]
    v = Homotopy_Method.H(functions.f(angles[:,0]), functions.g(angles[:,0]), 0)[1]

    pts.set_data(u,v)

    for i in range(0,20):
        writer.grab_frame()

    for k in range(1,6):
        for t in np.linspace((k-1)/5, k/5, 30):
            x = Homotopy_Method.H(functions.f(theta), functions.g(theta), t)[0]
            y = Homotopy_Method.H(functions.f(theta), functions.g(theta), t)[1]
        
            #Points after just deforming the curves
            u = Homotopy_Method.H(functions.f(angles[:,k-1]), functions.g(angles[:,k-1]), t)[0]
            v = Homotopy_Method.H(functions.f(angles[:,k-1]), functions.g(angles[:,k-1]), t)[1]
            curves.set_data(x,y)
            pts.set_data(u,v)
            writer.grab_frame()


        #Points after adjustment phase
        t = angles[:,k-1]
        for i in range(1,6):
            t = angles[:,k-1] + i*(angles[:,k]-angles[:,k-1])/5
            u = Homotopy_Method.H(functions.f(t), functions.g(t), k/5)[0]
            v = Homotopy_Method.H(functions.f(t), functions.g(t), k/5)[1]
        
            pts.set_data(u,v)
            writer.grab_frame()

    for a in range(0,30):
        writer.grab_frame()