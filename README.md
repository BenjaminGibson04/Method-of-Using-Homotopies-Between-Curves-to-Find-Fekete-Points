# Method-of-Using-Homotopies-Between-Curves-to-Find-Fekete-Points
This repository includes an algorithm in Python that uses Homotopies between a circle and a smooth closed curve to find Fekete points on the domain that is contained inside the closed curve. Documentation discussing how the method works, comparison of computation time to other methods, and a brief description of various applications.

##Introduction
When performing polynomial interpolation, our goal is to solve the sum of least squares problem $V\vec x = \vec b$, where $V$ is the Vandermonde matrix
```math
V = \begin{pmatrix}
  1 & z_1 & z_1^2 & \cdots & z_1^n\\
  1 & z_2 & z_2^2 & \cdots & z_2^n\\
  | & | & | & \cdots & |\\
  1 & z_n & z_n^2 & \cdots & z_n^n\\
\end{pmatrix}.
```
Ideally we want to find points $z_1,\dots,z_n\in \Omega$ which prevent vector columns of $V$ from being almost linearly dependent, making the sum of least squares problem more stable. We want to maximize
```math
\det|V| = \prod_{1 \leq i < j \leq n}|z_i - z_j|.
```
or equivalently
```math
\max_{z_1,\dots,z_n\in\Omega} \sum_{1 \leq i < j \leq n}\log|z_i - z_j|.
```
By the Maximum Modulus Principle, 
#Method
