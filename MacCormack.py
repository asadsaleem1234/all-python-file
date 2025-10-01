import numpy as np
import matplotlib.pyplot as plt

staked_array = []
num_cell = 30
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

print(A)
F = 1
fig, axis = plt.subplots()
pcm = axis.pcolormesh([T], cmap=plt.cm.jet, vmin=0, vmax=100)
plt.colorbar(pcm, ax=axis)

T_P = np.zeros(num_cell)
T_C = np.zeros(num_cell)
cfl = 0.8
T_x = np.zeros(num_cell)

for k in range(0,50):
    for i in range(0, num_cell):
        if i == 0:
            T_P[i] = T_P[i] = T[i] - cfl*(T[i]-weast_face_temp)
        else:
            T_P[i] = T_P[i] = T[i] - cfl*(T[i]-T[i-1])
        i = 0
    for j in range(0,num_cell):
        if j < num_cell-1:
            T_C[j] = 0.5*(T[j] + T_P[j] - cfl*(T_P[j+1]-T_P[j]))
        if j==num_cell-1 or j == num_cell :
            T_C[j] = T_C[j-1]

    T = T_C
    print(T_P, "T_P")
    print(T_C, "T_C")
    pcm.set_array(T_C)
    axis.set_title("Distribution at t: {:.3f} [s].".format(i))
    plt.pause(0.001)
    staked_array.append(T)
np.savetxt("large_matrix.txt", staked_array, fmt="%.2f", delimiter=", ")
plt.show()

