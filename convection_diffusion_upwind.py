import numpy as np
import matplotlib.pyplot as plt

staked_array = []
num_cell = 15
south_face_temp = 100
weast_face_temp = 100
noruth_face_temp = 20
east_face_temp = 20

A = np.zeros((num_cell*num_cell,num_cell*num_cell))
T = np.zeros(num_cell*num_cell)

#k = kn = ks = ke = kw =  1 #int(input("enter the value of heat coefficent")) #assumption is that the value of k is not changing wrt to distance
delv = 1
delx = delxn = delxs = delxe = delxw = 1 #assumption is that the uniform mesh we are considering
Area = An = As =  Ae = Aw = 1 #assumtion is that the width of the cell is uniform
Sp = 0
Sc = 0

a = 1 

for i in range(0, num_cell*num_cell):
    for j in range(0, num_cell*num_cell):
        if i == 0:
            if i == j:
                A[i,j] = 8
            if j == i+num_cell:
                A[i,j] = 1
            if j == i+1:
                A[i,j] = 1
        if i == num_cell-1:
            if i == j:
                A[i,j] = 8
            if j == i-1:
                A[i,j] = 2
            if j == i+num_cell:
                A[i,j] = 1
        if i == num_cell*num_cell-1:
            if i == j:
                A[i,j] = 8
            if j == i-1:
                A[i,j] = 2
            if j == i-num_cell:
                A[i,j] = 2
        if i == num_cell*num_cell - num_cell:
            if i == j:
                A[i,j] = 8
            if j == i+1:
                A[i,j] = 1
            if j == i-num_cell:
                A[i,j] = 2
        #south face temperature
        if i<num_cell:
            if i!= 0:
                if i!= num_cell-1:
                    if j == i-1:
                        A[i,j] = 2
                    if j == i+1:
                        A[i,j] = 1
                    if j == i+num_cell:
                        A[i,j] = 1
                    if  j == i:
                        A[i,j] = 7
        #north face temperature
        if i>=num_cell*num_cell - num_cell:
            if i != num_cell*num_cell-num_cell:
                if i != num_cell*num_cell-1:
                    if j == i-1:
                        A[i,j] = 2
                    if j == i+1:
                        A[i,j] = 1
                    if j == i-num_cell:
                        A[i,j] = 2
                    if j == i:
                        A[i,j] = 7
        #weast face temperature
        if (i)% num_cell == 0:
            if i!= 0:
                if i!= num_cell*num_cell - num_cell:
                    if j == i-num_cell:
                        A[i,j] = 2
                    if j == i+1:
                        A[i,j] = 1
                    if j == i+num_cell:
                        A[i,j] = 1
                    if j == i:
                        A[i,j] = 7
        #east face temperature
        if (i+1)% num_cell == 0:
            if i!= num_cell-1:
                if i!= num_cell*num_cell - 1:
                    if j == i-1:
                        A[i,j] = 2
                    if j == i-num_cell:
                        A[i,j] = 2
                    if j == i+num_cell:
                        A[i,j] = 1
                    if j == i:
                        A[i,j] = 7
        if (i)% num_cell != 0:
            if (i+1)% num_cell != 0:
                if i>(num_cell-1):
                    if i< num_cell*num_cell -num_cell:
                        if j == i-1:
                            A[i,j] = 2
                        if j == i-num_cell:
                            A[i,j] = 2
                        if j == i+1:
                            A[i,j] = 1
                        if j == i+num_cell:
                            A[i,j] = 1
                        if j == i:
                            A[i,j] = 6

F = 1
T_2D_1 = T.reshape(num_cell,num_cell)
fig, axis = plt.subplots()

pcm = axis.pcolormesh(T_2D_1, cmap=plt.cm.jet, vmin=20, vmax=100)
plt.colorbar(pcm, ax=axis)

for j in range(0,228):
    X = T.copy()
    for i in range(0, num_cell*num_cell):
    #for cell 1:
        if i ==0:
            X[i] = T[i] =  (weast_face_temp*3 + south_face_temp*3 + A[i,i+num_cell]*X[i+num_cell] +X[i+1]*A[i,i+1])/A[i,i]
    #for south east face cell:
        if i == num_cell-1:
            X[i] = T[i] = (X[i-1]*A[i,i-1] + X[i+num_cell]*A[i,i+num_cell] + south_face_temp*3 + east_face_temp*2 )/A[i,i]
    #for north east face cell:
        if i == num_cell*num_cell-1:
            X[i] = T[i] = (X[i-1]*A[i,i-1] +X[i-num_cell]*A[i,i-num_cell] + noruth_face_temp*2 + east_face_temp*2 )/A[i,i]
        
    #for north weast face cell:
        if i == num_cell*num_cell - num_cell:
            X[i] = T[i] = (X[i+1]*A[i,i+1] + X[i-num_cell]*A[i,i-num_cell] + noruth_face_temp*2 + weast_face_temp*3 )/A[i,i]
    #for south face cell:
        if i<num_cell:
            if i != 0:
                if i != num_cell-1:
                    X[i] = (T[i-1]*A[i,i-1] + south_face_temp*3 + T[i+1]*A[i,i+1]+T[i+num_cell]*A[i,i+num_cell])/A[i,i]
    #for north face cell:
        if i>=num_cell*num_cell - num_cell:
            if i != num_cell*num_cell-num_cell:
                if i != num_cell*num_cell-1:
                    X[i] = (T[i-1]*A[i,i-1] + noruth_face_temp*2 + T[i+1]*A[i,i+1] +T[i-num_cell]*A[i,i-num_cell])/A[i,i]
    #for weast face cell:
        if (i)% num_cell == 0:
            if i!= 0:
                if i!= num_cell*num_cell - num_cell:
                    X[i] = (weast_face_temp*3 + T[i-num_cell]*A[i,i-num_cell] + T[i+1]*A[i,i+1] +T[i+num_cell]*A[i,i+num_cell])/A[i,i]
    #for east face cell:
        if (i+1)% num_cell == 0:
            if i!= num_cell-1:
                if i!= num_cell*num_cell - 1:
                    X[i] = (east_face_temp*2 + T[i-num_cell]*A[i,i-num_cell] + T[i-1]*A[i,i-1] + T[i+num_cell]*A[i,i+num_cell])/A[i,i]
    # for remaining cell:
        if (i)% num_cell != 0:
            if (i+1)% num_cell != 0:
                if i>(num_cell-1):
                    if i< num_cell*num_cell -num_cell:
                        X[i] = ( T[i-1]*A[i,i-1] + T[i-num_cell]*A[i,i-num_cell] + T[i+1]*A[i,i+1] +T[i+num_cell]*A[i,i+num_cell] )/A[i,i]

    T= X
    T_2D = T.reshape(num_cell,num_cell)
    print(T_2D)
    pcm.set_array(T_2D)
    axis.set_title("Distribution at t: {:.3f} [s].".format(i))
    plt.pause(0.1)
staked_array.append(T)
np.savetxt("large_matrix.txt", staked_array, fmt="%.2f", delimiter=", ")
print(T_2D)
plt.show()


