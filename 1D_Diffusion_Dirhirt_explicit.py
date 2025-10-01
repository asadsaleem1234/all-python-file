import numpy as np

num_cell = 5#int(input("enter the number of cell in 1D : "))
east_boundary_codition = 100
weast_boundary_codition = 100

k = ke = kw =  1 #int(input("enter the value of heat coefficent")) #assumption is that the value of k is not changing wrt to distance
delv = 1
delx = delxe = delxw = 1 #assumption is that the uniform mesh we are considering
A = Ae = Aw = 1 #assumtion is that the width of the cell is uniform
Sp = 0
Sc = 0

ae = (ke*Ae)/delxe #also applied when unifrom mesh outher wise in loop
aw = (kw*Aw)/delxw #also applied when unifrom mesh outher wise in loop
ap_o = 2
ap = ap_o + ae +aw
ap_0 = ae + ap
ap_last = aw + ap
b = np.zeros(num_cell) + Sc*delv
X = np.zeros(num_cell) + 20

#for east boundary conditon
ape = aw + Sp*delv
apw = aw + Sp*delv
b[-1] = (east_boundary_codition + Sc*delv)

#for weast boundary conditon
apw = ae + Sp*delv
b[0] = (weast_boundary_codition + Sc*delv)

print(b)
print(X)

T = X # Plate is initially as 20 degres C
# Boundary Conditions 

T[0] = b[0]
T[-1] = b[-1]

print(T)

for j in range (0,5):
    k = T.copy()
    # k[0] =  (T[0]*((2*Aw*kw)/delx)+T[1])/ap_0
    # k[-1] = (T[-1]*((2*Aw*kw)/delx)+T[num_cell-2])/ap_last
    k[0] = 100
    k[-1] = 100
    for i in range (1,num_cell-1):
        k[i] = (T[i-1]+T[i+1])/ap_o
    T = k
    print(k)
    k[0] = 100
    k[-1] = 100

