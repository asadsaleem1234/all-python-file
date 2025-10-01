import numpy as np
T = np.zeros(5) + 20 # Plate is initially as 20 degres C
# Boundary Conditions 

T[0] = 100
T[-1] = 100

print(T)

for j in range (0,143):
    k = T.copy()
    for i in range (1,4):
        k[i] = (T[i-1]+T[i+1])/2
    T = k
    print(k)