import numpy as np
import math
from numpy import sin, cos, pi
import matplotlib.pyplot as plt
import functools
import functions
import Gradient_Descent 
from rich.console import Console
import atexit

status = Console().status("[bold green]Running...")
status.start()
atexit.register(status.stop)

#f - starting curve
#g - ending curve
#N - number of Fekete points
#M - number of time intervals
def Homotopy_Method(f, g, N, M):
    angles = np.zeros((N,M+1))
    Fekete_pts = np.zeros((N,M+1,2))

    for i in range(0,N):
        angles[i,0] = 2*pi*i / N # angles for the Fekete points of the circle
    Fekete_pts[:,0,0] = H(f(angles[:,0]),g(angles[:,0]), 0)[0]
    Fekete_pts[:,0,1] = H(f(angles[:,0]),g(angles[:,0]), 0)[1]


    for k in range(1,M+1):
        #deform the curve by an interval of 1/M, 
        new_points = H(f(angles[:,k-1]), g(angles[:,k-1]), k/M)

        #adjust the points on the curve, perform gradient descent with respect to the angles.
        D = np.zeros((N,2))
        D[:,0] = 0
        D[:,1] = 2*pi

        #personal note: functool.partial fixes the values for the inputs x,y,t
        #plt.plot(angles[:,k-1], vander_det(angles[:,k-1], f, g, k/M))
        angles[:,k] = Gradient_Descent.GD(functools.partial(vander_det, x = f, y = g, t = k/M), angles[:,k-1], D)
        Fekete_pts[:,k,0] = H(f(angles[:,k]),g(angles[:,k]), k/M)[0]
        Fekete_pts[:,k,1] = H(f(angles[:,k]),g(angles[:,k]), k/M)[1]

    #Display the curves of changing fekete pts
    #Commented out for computing computation times
    plt.figure()
    for i in range(0,N):
        plt.plot(Fekete_pts[i,:,0],Fekete_pts[i,:,1])
    I = np.linspace(0,2*pi,100)
    plt.plot(f(I)[0], f(I)[1])
    plt.plot(g(I)[0], g(I)[1])
    plt.grid()
    plt.title(r"Fekete Points for $H:C \to \partial\Omega$")
    plt.show()
    return angles


#Homotopy
def H(x, y, t):
    return (1 - t)*np.array(x) + t*np.array(y)

#RSign of the absolute value of determinant of the vandermonde matrix is flipped so we can use this GD.
def vander_det(theta, x, y, t):
    z = 1
    for j in range(1,theta.size):
        for i in range(0,j):
            z = z + np.log( np.linalg.norm( H(x(theta[i]), y(theta[i]), t) - H(x(theta[j]), y(theta[j]), t)) )
    return -1*z

#Testing line. keep this 
Homotopy_Method(functions.f, functions.g,12,30)

