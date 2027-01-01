import numpy as np

#Assume the domain is a hyperrectangle [a,b] x [c,d] x ... [y,z]
def GD(f,x0, domain):
    x = x0
    Df = np.zeros(x0.size)
    

    while True:
        #intialize step size
        a = np.linalg.norm(domain[:,1]-domain[:,0])

        #Calcualte gradient
        for i in range(0,x0.size):
            e = np.zeros(x0.size)
            e[i] = 1
            Df[i] = (f(x+ (10**(-5))*e) - f(x)) / 10**-5

        if np.linalg.norm(Df) < 10**-4: #we are at an extrema
            break
            
        Df = Df / np.linalg.norm(Df)

        #step size may push the point out of the domain. shrink it down until we fit
        while np.any((x-a*Df < domain[:,0]) | (x-a*Df > domain[:,1])) and a > 10**-3:
            a = 0.9*a

        if a <= 10**-4: #step size has been shrunken down to the point where we go nowhere. So we have the boundary of the domain
            walls_hit = np.where(((x-a*Df < domain[:,0]) | (x-a*Df > domain[:,1])) == True)
            Df[walls_hit] = 0 #we will now be traversing along the walls we hit, as the optimal solution will lie there
            Df = Df / np.linalg.norm(Df)
        
            #We could have (almost) zeroed out Df. check
            if np.linalg.norm(Df) < 10**-4:
                    break

            #we need to reset the step size and find an appropiate one again
            a = np.linalg.norm(domain[:,1]-domain[:,0])
            while np.any((x-a*Df < domain[:,0]) | (x-a*Df > domain[:,1])) and a > 10**-4:
                a = 0.9*a

        #prevent saddling
        while f(x-a*Df) >= f(x):
            a = a / 2
            if a <= 10**-4: #we are at a minimum
                return x

        x_prev = x
        x = x - a*Df

        if abs(f(x)-f(x_prev)) / np.linalg.norm(x-x_prev) <= 10**-4: #we are at a minima
            break
    return x