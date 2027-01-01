import numpy as np
import math
from numpy import sin, cos, pi
import matplotlib.pyplot as plt
import functools
from functions import f, g
import Gradient_Descent 
from time import time
import Homotopy_Method

rng = np.random.default_rng()

D = np.zeros((12,2))
D[:,0] = 0
D[:,1] = 2*pi

#compare time to compute Fekete points using just gradient descent vs using Homotopy method
#Also look at how computation time changes with more steps in curve deformation
#Choose 1 - 10 pts, and number of steps in time 1 - 20
Homotopy_computation_times = np.zeros((12,7))  #_pts x time_step_#
GD_computation_times = np.zeros(12) # #_pts x 1
for N in range(1,13):
    for M in range(1,8):
        t0 = time()
        Homotopy_Method.Homotopy_Method(f, g, N, M)
        tf = time()
        Homotopy_computation_times[N-1, M-1] = tf-t0
    t0 = time()
    #GD with random starting points
    Gradient_Descent.GD(functools.partial(Homotopy_Method.vander_det, x = f, y = g, t = 1), np.random.uniform(0,2*pi, 12), D)
    tf = time()
    GD_computation_times[N-1] = tf-t0

x = np.linspace(1,12,12)
plt.figure()
plt.ylim(-0.5,10)
plt.xlabel("Number of Fekete Points")
plt.ylabel("Computation Time (seconds)")
for i in range(0,7):
    plt.scatter(x, Homotopy_computation_times[:,i], label=f"{i+1} steps")
plt.scatter(x, GD_computation_times[:], label="Pure GD", color='k', linestyle='--')
plt.title('Computation Time of Fekete Pts With Multiple \n Homotopy Steps Sizes vs Gradient Descent')
plt.legend()
plt.show()