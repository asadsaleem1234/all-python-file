import numpy as np
import matplotlib.pyplot as plt

staked_array = []
num_cell = 30
south_face_temp = 100
weast_face_temp = 100

A = np.zeros((num_cell,num_cell))
T = np.zeros(num_cell)

#k = kn = ks = ke = kw =  1 #int(input("enter the value of heat coefficent")) #assumption is that the value of k is not changing wrt to distance
delv = 1
delx = delxn = delxs = delxe = delxw = 1 #assumption is that the uniform mesh we are considering
Area = An = As =  Ae = Aw = 1 #assumtion is that the width of the cell is uniform
Sp = 0
Sc = 0

a = 1 
for i in range(0,num_cell):
    for j in range(0,num_cell):
        if (i == j):
            A[i,j] = 1
    if i>=num_cell:
        A[i,i-num_cell] = a
    if i!= 0:
        A[i,i-1] = a

F = 1
# T_2D_1 = T.reshape(num_cell,num_cell)
# fig, axis = plt.subplots()

# pcm = axis.pcolormesh(T_2D_1, cmap=plt.cm.jet, vmin=0, vmax=0.5)
# plt.colorbar(pcm, ax=axis)

print(A)
X = T.copy()
for j in range(0,1):
    for i in range(0, num_cell):
    #for cell 1:
        if i ==0:
            T[i] = X[i] =  (weast_face_temp*F)/A[i,i]
    # for remaining cell:
        
        if i!= 0:
            X[i] = ( T[i-1]*F )/A[i,i]
    T = X
print(X)
T_e = np.zeros(num_cell)+20
for j in range(0,4):
    for i in range(0,num_cell):
        if i ==0:
            T_e[i] =  100
        if i!= 0:   
            T_e[i] = 0.8*X[i-1] + 0.2*X[i]
    X = T_e
print(T_e)