# Method-of-Using-Homotopies-Between-Curves-to-Find-Fekete-Points
This repository includes an algorithm in Python that uses Homotopies between a circle and a smooth closed curve to find Fekete points on the domain that is contained inside the closed curve. Documentation discussing how the method works, comparison of computation time to other methods, and a brief description of various applications.

## Introduction
When performing polynomial interpolation, our goal is to solve the sum of least squares problem $V\vec x = \vec b$, where $V$ is the Vandermonde matrix
```math
V = \begin{pmatrix}
  1 & z_1 & z_1^2 & \cdots & z_1^n\\
  1 & z_2 & z_2^2 & \cdots & z_2^n\\
  | & | & | & \cdots & |\\
  1 & z_n & z_n^2 & \cdots & z_n^n\\
\end{pmatrix}.
```
Ideally we want to find points $z_1,\dots,z_n\in \Omega \subset \mathbb{C}$ which prevent vector columns of $V$ from being almost linearly dependent, making the sum of least squares problem more stable. We want to maximize
```math
\det|V| = \prod_{1 \leq i < j \leq n}|z_i - z_j| \hspace{0.8cm} \text{or equivalently } \sum_{1 \leq i < j \leq n}\log|z_i - z_j|.
```
(By the Maximum Modulus Principle, Fekete points will lie on the boundary $\partial\Omega$.)

# Method
On the unit circle $C$, the Fekete points are the roots of unity (this can be shown using [Hadamard's Determinant Inequality](https://en.wikipedia.org/wiki/Hadamard%27s_inequality)). Using this, we will continuously deform the circle into $\partial\Omega$, and follow where the Fekete points will move. However these points will not remain Fekete points on the curve during the deformation. Periodically we will adjust the points on the curve to Fekete pts using Gradient Descent while the curve is deforming. 

<p align="center">
<img width="600" height="400" alt="Fekete_Configuration" src="https://github.com/user-attachments/assets/7c49fde3-cce9-4321-ac53-f5670498078e" />
<p>


## Steps
1. ### **Paramerize the curves**:
   The circle is $\gamma_1:[0,2\pi] \to \mathbb{R}^2$, \hspace{0.3cm}$\gamma_1(\theta) = (\cos\theta, \sin\theta)$.
   For $\partial\Omega$, given a discrete set of points $\{z_i\}_{i=1}^k \in \partial\Omega$, apply the **Fast Fourier Transform** to find a smooth approximation
```math
\gamma_2: [0,2\pi] \to \mathbb{R}^2, \hspace{0.4cm}\gamma_2(\theta) = \sum_{n=0}^K(a_n,b_n)\cos(n\theta) + (\alpha_n,\beta_n)\sin(n\theta).
```
2. ### **Create the deformation**:
   The deformation is $H:[0,1] \times [0,2\pi] \to \mathbb{R}^2$
```math
H(t,\theta) = (1-t)\gamma_1(\theta) + t\gamma_2(\theta).
```

3. ### **Deform and adjust**:
   The curve will deform over $M$ periods of length $1/M$. After each period, perform a gradient descent on
```math
-\sum_{1 \leq i < j \leq n}\log|H(k/M,\theta_i) - H(k/M,\theta_j)|,
```
  with an initial $\vec \theta$ being the $\theta_i$'s for the current points on the curve $H(k/M,\theta)$. We then get the Fekete points for the   current curve. 

4. ### Repeat step 3 until $t=1$.

## Computation Time vs Computation Time of Gradient Descent.
Here is an example of the difference in computation time using this method with various time step intervals versus using just Gradient Descent with randomly selected starting points, for the curve
```math
  \gamma(\theta) = (\cos\theta+\sin\theta, \sin\theta - \sin(3\theta)/3).
```

<p align="center">
<img width="639" height="475" alt="Screenshot 2027-01-01 at 2 15 06 AM" src="https://github.com/user-attachments/assets/f1a0ae33-750a-4de6-a43f-3dbbdc44aa1d" />
<p>
  
- Computation time increases fast as the number of Fekete points increases
- For randomly chosen starting points, GD appears to be significantly slower than using a homotopy with adjustments for just a couple points.
- This suggests that using this method for finding lots of Fekete points could be inefficient. However, it could be effective for finding jew a couple Fekete points. Knowing where just a few Fekete points go, we may then be able to make guesses where the rest of the Fekete points will be, and use that as an initial guess for using Gradient Descent or other methods by their self.
- Differences in computation times will differ for different curves.


## Questions for Further Exploration
1. Notice the paths of the Fekete points on the homotopy:
<p align="center">
<img width="584" height="446" alt="Screenshot 2027-01-01 at 3 46 33 AM" src="https://github.com/user-attachments/assets/97a74e93-883c-4f06-8092-beb6d26ed9e6" />
<p>
  There is not a clear visual understanding of these paths. Further study of the deformation of the curves and how the Fekete points change may lead to a to clearly predict these paths. 
2. How might such paths of the Fekete points differ depending on the number of points. 
3. Might deforming the curve with differing time steps change the efficiency of this method? Ho might we be able to minimize the time it takes for GD to adjust the points?


## Potential Applications
1. ### **Electrons In a Closed Space**:
   electrons push each other.  If each electron in a closed space represents a point, the positions of the electrons will move to the Fekete points. Using the homotopy method can help us understand how electrons might move when a closed space is changing.
3. ### **Minimizing Sensor Interference**:
   When setting multiple sensors in an environment, two sensors will interfere with each other more the closer they are. As such, we want to try and distance every pair of sensors as far away as to minimize the total interference for all the sensors in the entire environment.
5. ### **Setting Up Boundary Value Problems for PDEs**:
   Given a non-rectangular and non-circle domain $\Omega$ for a boundary value problem, picking the Fekete points of the domain lets us find a polynomial $p$ that is similar to the boundary $\partial\Omega$, which is also smooth. Additionally, using the Fekete points, find what the solution $u$ will equal at those points. Then we can say $u$ equals the smooth function $p$ on $\partial \Omega$. We can then solve for $u$ with a smooth boundary, which is much easier than if it wasn't smooth

