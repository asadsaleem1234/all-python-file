import numpy as np
import matplotlib.pyplot as plt

staked_array = []
num_cell = 15
north_face_temp = 100
south_face_temp = 100
weast_face_temp = 100
east_face_temp = 100
A = np.zeros((num_cell*num_cell,num_cell*num_cell))
X = np.zeros(num_cell*num_cell) + 20

for i in range(0,num_cell*num_cell):
    if i>num_cell:
        if i < (num_cell*num_cell)-num_cell:
            if((i+1)%num_cell)!=0:
                if((i)%num_cell)!=0:
                    A[i,i-1] = 1
                    A[i,i+1] = 1
                    A[i,i+num_cell] = 1
                    A[i,i-num_cell] = 1
                    A[i,i] = 4
    if (i<= (num_cell-1)):
        if (i % num_cell != 0):
            if ((i+1)% num_cell != 0):
                A[i,i+1] = 1
                A[i,i-1] = 1
                A[i,i+num_cell] = 1
                A[i,i] = 5
    if (i> (num_cell*num_cell - num_cell-1)):
        if (i % num_cell != 0):
            if ((i+1)% num_cell != 0):
                A[i,i+1] = 1
                A[i,i-1] = 1
                A[i,i-num_cell] = 1
                A[i,i] = 5
       
    if (i % num_cell == 0):
        if (i>= (num_cell-1)):
                if (i <= (num_cell*num_cell - num_cell-1)):
                    A[i,i+1] = 1
                    A[i,i+num_cell] = 1
                    A[i,i-num_cell] = 1
                    A[i,i] = 5
    if ((i+1)% num_cell == 0):
        if (i> (num_cell-1)):
                if (i<= (num_cell*num_cell - num_cell-1)):
                    A[i,i-1] = 1
                    A[i,i+num_cell] = 1
                    A[i,i-num_cell] = 1
                    A[i,i] = 5
        
A[0,0] = 6
A[0,1] = 1
A[0,num_cell] = 1
A[num_cell-1,num_cell-1] = 6
A[num_cell-1,num_cell-2] = 1
A[num_cell-1,2*num_cell-1] = 1
A[(num_cell*num_cell)-num_cell,(num_cell*num_cell)-num_cell] =6
A[(num_cell*num_cell)-num_cell,(num_cell*num_cell)-num_cell+1] =1
A[(num_cell*num_cell)-num_cell,(num_cell*num_cell)-2*num_cell] =1
A[-1,-1] = 6
A[-1,-2] = 1
A[-1,-num_cell-1] = 1
print(A)

T = X
print(T)
T_2D_1 = T.reshape(num_cell,num_cell)
fig, axis = plt.subplots()

pcm = axis.pcolormesh(T_2D_1, cmap=plt.cm.jet, vmin=0, vmax=100)
plt.colorbar(pcm, ax=axis)

k = np.zeros(num_cell*num_cell)

k[0] = (2*south_face_temp + 2*weast_face_temp + T[1] +T[num_cell] )/6
k[num_cell-1] = (2*south_face_temp + 2*east_face_temp + T[num_cell-2] + T[2*num_cell-1])/6
k[(num_cell*num_cell)-num_cell] = (2*weast_face_temp + 2*north_face_temp + T[(num_cell*num_cell)-num_cell+1] +T[(num_cell*num_cell)-2*num_cell])/6
k[-1] = (2*north_face_temp + 2*east_face_temp + T[(num_cell*num_cell)-2] + T[(num_cell*num_cell)-num_cell-1])/6
for i in range(0,num_cell*num_cell-1):
        
        if i>num_cell:
            if i < (num_cell*num_cell)-num_cell:
                if((i+1)%num_cell)!=0:
                    if((i)%num_cell)!=0:
                        k[i] = (A[i,i-1]*T[i-1] + A[i,i+1]*T[i+1] + A[i,i+num_cell]*T[i+num_cell] + A[i,i+num_cell]*T[i-num_cell])/4
        if (i<= (num_cell-1)):
            if (i % num_cell != 0):
                if ((i+1)% num_cell != 0):
                    k[i] = (2*south_face_temp + T[i+1]*A[i,i+1] + T[i-1]*A[i,i-1] + T[i+num_cell]*A[i,i+num_cell])/5
                
        if (i> (num_cell*num_cell - num_cell-1)):
            if (i % num_cell != 0):
                if ((i+1)% num_cell != 0):
                    k[i] = (2*north_face_temp +T[i+1]*A[i,i+1] +T[i-1]*A[i,i-1] +T[i-num_cell]*A[i,i-num_cell])/5
       
        if (i % num_cell == 0):
            if (i>= (num_cell-1)):
                    if (i <= (num_cell*num_cell - num_cell-1)):
                        k[i] = (2*weast_face_temp + T[i+1]*A[i,i+1]  +T[i+num_cell]*A[i,i+num_cell] + T[i-num_cell]*A[i,i-num_cell])/5
                        
        if ((i+1)% num_cell == 0):
            if (i> (num_cell-1)):
                    if (i<= (num_cell*num_cell - num_cell-1)):
                        k[i] = (2*east_face_temp  + T[i-1] + T[i+num_cell] + T[i-num_cell])/5
print(k.reshape(num_cell,num_cell))
for i in range(0,50):
    T_e = k.copy()
    for j in range(0,num_cell*num_cell):
        if j ==0:
            T_e[j] = (k[1] + k[num_cell] + 2*south_face_temp + 2*weast_face_temp )/6
            print(k[num_cell])
        if j == num_cell-1:
            T_e[j] = (k[1] + k[num_cell+2] + 2*south_face_temp + 2*east_face_temp)/6
        if j == (num_cell*num_cell)-num_cell:
            T_e[j] = (k[j+1] + k[j-num_cell] + 2*weast_face_temp + 2*north_face_temp)/6
        if j == num_cell*num_cell-1:
            T_e[j] = (k[j-1] + k[j-num_cell] + 2*north_face_temp + 2*east_face_temp)/6
        if j>num_cell:
            if j < (num_cell*num_cell)-num_cell:
                if((j+1)%num_cell)!=0:
                    if((j)%num_cell)!=0:
                        T_e[j] = (A[j,j-1]*k[j-1] + A[j,j+1]*k[j+1] + A[j,j+num_cell]*k[j+num_cell] + A[j,j+num_cell]*k[j-num_cell])/4
        if (j<= (num_cell-1)):
            if (j % num_cell != 0):
                if ((j+1)% num_cell != 0):
                    T_e[j] = (2*south_face_temp + k[j+1] + k[j-1] + k[j+num_cell])/5
        if (j> (num_cell*num_cell - num_cell-1)):
            if (j % num_cell != 0):
                if ((j+1)% num_cell != 0):
                    T_e[j] = (2*north_face_temp +k[j+1] +k[j-1]+k[j-num_cell])/5
        if (j % num_cell == 0):
            if (j>= (num_cell-1)):
                if (j <= (num_cell*num_cell - num_cell-1)):
                    T_e[j] = (2*weast_face_temp + k[j+1]  +k[j+num_cell] + k[j-num_cell])/5
        if ((j+1)% num_cell == 0):
            if (j> (num_cell-1)):
                if (j<= (num_cell*num_cell - num_cell-1)):
                    T_e[j] = (2*east_face_temp  + k[j-1]+k[j+num_cell] + k[j-num_cell])/5
    print(T_e.reshape(num_cell,num_cell))
    k = T_e
    T_2D = T_e.reshape(num_cell,num_cell)
    print(T_2D)
    pcm.set_array(T_2D)
    axis.set_title("Distribution at t: {:.3f} [s].".format(i))
    plt.pause(0.1)
    staked_array.append(T)
np.savetxt("large_matrix.txt", staked_array, fmt="%.2f", delimiter=", ")
plt.show()