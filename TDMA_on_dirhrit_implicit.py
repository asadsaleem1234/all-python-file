import numpy as np

num_cell = 30
east_boundary_codition = 400
weast_boundary_codition = 100

k = ke = kw =  1 #assumption is that the value of k is not changing wrt to distance
delv = 1
delx = delxe = delxw = 1 #assumption is that the uniform mesh we are considering
A = Ae = Aw = 1 #assumtion is that the width of the cell is uniform
Sp = 0
Sc = 0

ae = (ke*Ae)/delxe #also applied when unifrom mesh outher wise in loop
aw = (kw*Aw)/delxw #also applied when unifrom mesh outher wise in loop

ap = ae + aw + Sp*delv
a_arry = [ae,ap,aw]

A =  np.zeros((num_cell,num_cell))
B = np.zeros((num_cell,num_cell+2))
b = np.zeros(num_cell) + Sc*delv
D = np.zeros((num_cell,num_cell+1))
Y = np.zeros(num_cell) + 20
print(D)
#for east boundary conditon
ape = ae + Sp*delv
apw = aw + Sp*delv
A[-1,-1] = 2*ape + apw
A[-1,num_cell-2] = aw
B[-1,num_cell] = 2*ape + apw
B[-1,num_cell-1] = aw
b[-1] = (east_boundary_codition + Sc*delv)*2

#for weast boundary conditon
apw = ae + Sp*delv
A[0,0] = apw*2 +ape
A[0,1] = ape
B[0,1] = apw*2 +ape
B[0,2] = ape
b[0] = (weast_boundary_codition + Sc*delv)*2

#the matrix A without boudary condtion
for i in range (0,num_cell-2):
    v = 0
    a = i
    c = a+2
    for j in range(a,c+1):
        A[[i+1],[j]] = a_arry[v]
        B[[i+1],[j+1]] = a_arry[v]
        v = v+1

for y in range(0,num_cell):
    for z in range(0,num_cell):
        D[y,z] = A[y,z]
for x in range(0,num_cell):
    D[x,num_cell] = b[x]
print(D) 

# print(A)
# print(B)

P = np.zeros(num_cell+1)
Q = np.zeros(num_cell+1)

for i in range(0,num_cell):
    a_i = B[i,i+1]
    b_i = B[i,i+2]
    c_i = B[i,i]
    d_i = D[i,num_cell]
    P[i+1] = (b_i/(a_i - c_i*P[i]))
    Q[i+1] = (d_i+Q[i])/(a_i - c_i*P[i])
# print(P)
# print(Q)
for l in range(0,2):
    X = Y.copy()
    X[-1] = Q[-1]
    print(X)
    f = num_cell-2
    for alisha in range(0,num_cell-1):
        X[f] = P[f+1]*X[f+1] + Q[f+1]
        f = f-1
    # print(X)
    n = X.copy()
    for i in range (1,num_cell-1):
        n[i] = (X[i-1]+X[i+1]+Y[i])/3
    Y =X
    print(n)