import numpy as np
import matplotlib.pyplot as plt

# Parameters
nx = 20  # Number of cells (increased for stability)
L = nx  # Domain length (each cell is 1m)
dx = 1.0  # Cell size
c = 1.0  # Wave speed
dt = 0.8  # Time step
cfl = c * dt / dx  # CFL number
nt = 50  # Number of time steps

# Grid
x = np.linspace(0, L, nx)  # Cell centers

# Initial condition
u = np.zeros(nx)  # Initialize u to 0
u[0] = 100  # Boundary condition at x=0

# Time-stepping loop
for n in range(nt):
    u_new = np.zeros(nx)
    for i in range(nx):
        if i == 0:
            # Boundary condition at x=0
            u_new[i] = 100
        elif i == 1:
            # First-order upwind for i=1
            u_new[i] = u[i] - cfl * (u[i] - u[i-1])
        elif i == 2:
            # Second-order upwind for i=2
            u_new[i] = u[i] - cfl * (1.5 * u[i] - 2 * u[i-1] + 0.5 * u[i-2])
        else:
            # QUICK scheme for i >= 3
            u_new[i] = u[i] - cfl * (
                (3/8) * u[i] - (9/8) * u[i-1] + (3/8) * u[i-2] + (1/8) * u[i-3]
            )
    
    # Update solution
    u = u_new

    # Print solution at selected time steps
    if (n + 1) % 10 == 0:
        print(f"Time step {n+1}: u = {u}")

# Plot final solution
plt.plot(x, u, marker='o', label="QUICK Scheme")
plt.xlabel("x (m)")
plt.ylabel("u(x)")
plt.title("QUICK Scheme for 1D Convection Equation")
plt.legend()
plt.grid()
plt.show()