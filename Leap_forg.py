import numpy as np
import matplotlib.pyplot as plt

staked_array = []
num_cell = 150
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
pcm = axis.pcolormesh([T], cmap=plt.cm.jet, vmin=0, vmax=0.5)
plt.colorbar(pcm, ax=axis)

T_i = np.zeros(num_cell)
T_l = np.zeros(num_cell)
cfl = 1

print(T)
for j in range(0,150):
    X = T.copy()
    for i in range(0, num_cell):
    #for cell 1:
        if i ==0:
            X[i] =  (weast_face_temp*F)/A[i,i]
        else:
        # for remaining cell:
            X[i] = ( T[i-1]*F)/A[i,i]

        if i ==0:
            T_i[i] = (T[i] + weast_face_temp)/(1+cfl)
        else:
            T_i[i] = (T[i] + X[i-1])/(1+cfl)
        if i ==0:
            T_l[i] = T[i] - 2*cfl*(T_i[i]-weast_face_temp)
        else:
            T_l[i] = T[i] - 2*cfl*(T_i[i]-T[i-1])
        

    T = T_i 
    print(T_l, "T_l")
    pcm.set_array(T_l)
    axis.set_title("Distribution at t: {:.3f} [s].".format(i))
    plt.pause(0.001)
    staked_array.append(T)
np.savetxt("large_matrix.txt", staked_array, fmt="%.2f", delimiter=", ")
plt.show()

