import numpy as np
import matplotlib.pyplot as plt

#boundary conditions
num_cell = 8
east_pressure = 0
west_pressure = 1

P = np.zeros(num_cell+2) # 1D array with 2 ghost cells
P[0] = west_pressure # west boundary condition
P[-1] = east_pressure # east boundary condition
u = np.zeros(num_cell+1) # velocity array
P_dach = np.zeros(num_cell+2) # velocity at the cell center
u_actual = np.zeros(num_cell+1) # velocity at the cell center

row = 1.0 # density
U_bar = Ue_bar = Uw_bar = 1.0 # velocity at the cell center

for i in range(0,50):
    U = u.copy() # store the velocity for the next iteration
    j = 0
    if i == 0:
        for j in range(0,num_cell+1):
            U [j] = (P[j] - P[j+1])/(row*(Ue_bar + Uw_bar)) # velocity at the cell center
        for j in range(1,num_cell+1):
            P_dach[j] = ((U[j-1]-U[j])/(row*U_bar))/2

    else:
        for j in range(0,num_cell):
            if j == 0:
                U[j] = (u[j] + u[j+1] + P[j] - P[j+1])/(row*(Ue_bar + Uw_bar))
            else:
                U[j] = (u[j-1] + u[j+1] + P[j] - P[j+1])/(row*(Ue_bar + Uw_bar))
        for j in range(1,num_cell+1):
            P_dach[j] = ((U[j-1]-U[j])/(row*U_bar) + P_dach[j-1]+ P_dach[j+1])/(2*U_bar)
        
    for j in range(0,num_cell+1):
        u_actual[j] = U[j] + P_dach[j] -P_dach[j+1] # velocity at the cell center
    
    P = P + P_dach # update the pressure
    u  = u_actual.copy() # store the velocity for the next iteration
    print(u_actual)
# print("Velocity: ", U)
# print(P_dach)
