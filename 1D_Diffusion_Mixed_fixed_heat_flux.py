import numpy as np

num_cell = 5#int(input("enter the number of cell in 1D : "))
east_boundary_heat = 100
weast_boundary_heat = 100
h = 1 #convection coeffient


k = ke = kw =  1 #int(input("enter the value of heat coefficent")) #assumption is that the value of k is not changing wrt to distance
delv = 1
delx = delxe = delxw = 1 #assumption is that the uniform mesh we are considering
A = Ae = Aw = 1 #assumtion is that the width of the cell is uniform

east_boundary_free_stream_temperature = 100
weast_boundary_free_stream_temperature = 100

east_boundary_temperature = east_boundary_free_stream_temperature + (east_boundary_heat*(k + h *(delx/2))/k)
weast_boundary_temperature = weast_boundary_free_stream_temperature + (weast_boundary_heat*(k + h *(delx/2))/k)
            
Sp = 0
Sc = 0

ae = (ke*Ae)/delxe #also applied when unifrom mesh outher wise in loop
aw = (kw*Aw)/delxw #also applied when unifrom mesh outher wise in loop

ap = ae + aw + Sp*delv
a_arry = [ae,ap,aw]

A =  np.zeros((num_cell,num_cell))
b = np.zeros(num_cell) + Sc*delv
X = np.zeros(num_cell) + 20

#for east boundary conditon
ape = aw + Sp*delv
apw = aw + Sp*delv
A[-1,-1] = 2*ape + apw
A[-1,num_cell-2] = aw
b[-1] = (east_boundary_temperature + Sc*delv)

#for weast boundary conditon
apw = ae + Sp*delv
A[0,0] = apw*2 +ape
A[0,1] = ape
b[0] = (weast_boundary_temperature + Sc*delv)

#the matrix A without boudary condtion
for i in range (0,num_cell-2):
    v = 0
    a = i
    c = a+2
    for j in range(a,c+1):
        A[[i+1],[j]] = a_arry[v]
        v = v+1

print(A)
print(b)
print(X)

T = X # Plate is initially as 20 degres C
# Boundary Conditions 

T[0] = b[0]
T[-1] = b[-1]

print(T)

for j in range (0,16):
    k = T.copy()
    k[0] = T[0] = (T[0]*2+T[1])/A[0,0]
    k[-1] = T[-1] = (T[-1]*2+T[num_cell-2])/A[-1,-1]
    for i in range (1,num_cell-1):
        k[i] = (A[i,i-1]*T[i-1]+A[i,i+1]*T[i+1])/A[i,i]
    T = k
    print(k)
    k[0] = weast_boundary_temperature
    k[-1] = east_boundary_temperature
