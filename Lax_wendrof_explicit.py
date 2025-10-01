import numpy as np
import matplotlib.pyplot as plt

staked_array = []
num_cell = 130
weast_face_temp = 1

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

print(A)
F = 1
fig, axis = plt.subplots()
pcm = axis.pcolormesh([T], cmap=plt.cm.jet, vmin=0, vmax=1)
plt.colorbar(pcm, ax=axis)

for j in range(0,1):
    X = T.copy()
    for i in range(0, num_cell):
    #for cell 1:
        if i ==0:
            T[i] = X[i] =  (weast_face_temp*F)/A[i,i]
        else:
        # for remaining cell:
            X[i] = ( T[i-1]*F)/A[i,i]
T_e = np.zeros(num_cell)
cfl = 0.8
print(X,"X")
for k in range(0,90):
    for i in range(0, num_cell):
    #for cell 1:
        if i ==0:
            T_e[i] = X[i]*(1-cfl**2) + X[i+1]*(cfl/2)*(cfl-1) + weast_face_temp*(cfl/2)*(cfl+1)
        if i!= 0:
            if i<num_cell-1:
            # for remaining cell:
                T_e[i] = X[i]*(1-cfl**2) + X[i+1]*(cfl/2)*(cfl-1) + X[i-1]*(cfl/2)*(cfl+1)
        #for last cell
        if i == num_cell-1:
            T_e[i] = X[i]*(1-cfl**2) + X[i-1]*(cfl/2)*(cfl+1)

    X = T_e
    print(T_e, "T_e")
    pcm.set_array(T_e)
    axis.set_title("Distribution at t: {:.3f} [s].".format(i))
    plt.pause(0.001)
    staked_array.append(T)
np.savetxt("large_matrix.txt", staked_array, fmt="%.2f", delimiter=", ")
plt.show()

