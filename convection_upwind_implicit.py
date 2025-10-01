import numpy as np
import matplotlib.pyplot as plt

staked_array = []
num_cell = 5
south_face_temp = 100
weast_face_temp = 100

A = np.zeros((num_cell*num_cell,num_cell*num_cell))
T = np.zeros(num_cell*num_cell)

#k = kn = ks = ke = kw =  1 #int(input("enter the value of heat coefficent")) #assumption is that the value of k is not changing wrt to distance
delv = 1
delx = delxn = delxs = delxe = delxw = 1 #assumption is that the uniform mesh we are considering
Area = An = As =  Ae = Aw = 1 #assumtion is that the width of the cell is uniform
Sp = 0
Sc = 0

a = 1 
for i in range(0,num_cell*num_cell):
    for j in range(0,num_cell*num_cell):
        if (i == j):
            A[i,j] = 2
    if i>=num_cell:
        A[i,i-num_cell] = a
    if i!= 0:
        A[i,i-1] = a

F = 1
T_2D_1 = T.reshape(num_cell,num_cell)
fig, axis = plt.subplots()

pcm = axis.pcolormesh(T_2D_1, cmap=plt.cm.jet, vmin=0, vmax=100)
plt.colorbar(pcm, ax=axis)
# cfl = 0.8
T_i = np.zeros(num_cell*num_cell)
for l in range(0,8):
    for j in range(0,1):
        X = T.copy()
        for i in range(0, num_cell*num_cell):
        #for cell 1:
            if i ==0:
                T[i] = X[i] =  (weast_face_temp*F + south_face_temp*F)/A[i,i]
        #for south face cell:
            if i<num_cell:
                if i != 0:
                    X[i] = (T[i-1]*F + south_face_temp*F)/A[i,i]
        #for weast face cell:
            if (i)% num_cell == 0:
                if i!= 0:
                    if i>(num_cell-1):
                        X[i] = (weast_face_temp*F + T[i-num_cell]*F )/A[i,i]
        # for remaining cell:
            if (i)% num_cell != 0:
                if i!= 0:
                    if i>(num_cell-1):
                        X[i] = ( T[i-1]*F + T[i-num_cell]*F )/A[i,i]
    print(T.reshape(num_cell,num_cell))
    print(X.reshape(num_cell,num_cell))
    i = 0
    for i in range(0,num_cell*num_cell):
        if i ==0:
            T_i[i] = (south_face_temp + weast_face_temp + 2*T[i] )/4
        if i<num_cell:
            if i != 0:
                T_i[i] = (X[i-1] + south_face_temp + 2*T[i] )/4
        if (i)% num_cell == 0:
            if i!= 0:
                if i>(num_cell-1):
                    T_i[i] = (weast_face_temp + X[i-num_cell] + 2*T[i] )/4
        if (i)% num_cell != 0:
            if i!= 0:
                if i>(num_cell-1):
                    T_i[i] = ( X[i-1] + X[i-num_cell] + 2*T[i] )/4
    print(T_i.reshape(num_cell,num_cell))
    T = T_i.copy()
    T_2D = T_i.reshape(num_cell,num_cell)
    print(T_2D)
    pcm.set_array(T_2D)
    axis.set_title("Distribution at t: {:.3f} [s].".format(i))
    plt.pause(0.1)
    staked_array.append(T)
np.savetxt("large_matrix.txt", staked_array, fmt="%.2f", delimiter=", ")
plt.show()

