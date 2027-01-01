# Method-of-Using-Homotopies-Between-Curves-to-Find-Fekete-Points
This repository includes an algorithm in Python that uses Homotopies between a circle and a smooth closed curve to find Fekete points on the domain that is contained inside the closed curve. Documentation discussing how the method works, comparison of computation time to other methods, and a brief description of various applications.

When performing polynomial interpolation, our goal is to solve the sum of least squares problem $V\vec x = \vec b$, where $V$ is the Vandermonde matrix
```math
\begin{pmatrix}
  1 & z_1 & z_1^2 & \cdots & z_1^n\\
  1 & z_2 & z_2^2 & \cdots & z_2^n\\
  1 & z_3 & z_3^2 & \cdots & z_3^n\\
  | & | & | & \cdots & |\\
  1 & z_n & z_n^2 & \cdots & z_n^n\\
\end{pmatrix}
```
