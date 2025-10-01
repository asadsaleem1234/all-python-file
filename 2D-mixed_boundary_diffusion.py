import numpy as np
import matplotlib.pyplot as plt

staked_array = []
num_cell = 3
h = 1 #convection coeffienct

A = np.zeros((num_cell*num_cell,num_cell*num_cell))
X = np.zeros(num_cell*num_cell)

k = kn = ks = ke = kw =  1 #int(input("enter the value of heat coefficent")) #assumption is that the value of k is not changing wrt to distance
delv = 1
delx = delxn = delxs = delxe = delxw = 1 #assumption is that the uniform mesh we are considering
Area = An = As =  Ae = Aw = 1 #assumtion is that the width of the cell is uniform
Sp = 0
Sc = 0

ae = (ke*Ae)/delxe #also applied when unifrom mesh outher wise in loop
aw = (kw*Aw)/delxw #also applied when unifrom mesh outher wise in loop
an = (kn*An)/delxn #also applied when unifrom mesh outher wise in loop
aS = (ks*As)/delxs #also applied when unifrom mesh outher wise in loop

ap = an + aS+ ae + aw + Sp*delv
north_boundary_heat = 100
south_boundary_heat =100
weast_boundary_heat = 100
east_boundary_heat =100

north_boundary_free_stream_temperature = 20
south_boundary_free_stream_temperature = 20
east_boundary_free_stream_temperature = 20
weast_boundary_free_stream_temperature = 20

north_face_temp = north_boundary_free_stream_temperature + (north_boundary_heat*(k + h *(delx/2))/k)
south_face_temp = south_boundary_free_stream_temperature + (south_boundary_heat*(k + h *(delx/2))/k)
east_face_temp = east_boundary_free_stream_temperature + (east_boundary_heat*(k + h *(delx/2))/k)
weast_face_temp = weast_boundary_free_stream_temperature + (weast_boundary_heat*(k + h *(delx/2))/k)


v_arry = [aw,ap,ae]

print(v_arry)
d = 0
f = 0

for i in  range(0,num_cell*num_cell):
    
    c = i
    v = 0
    
    if i <num_cell*num_cell-num_cell:
        A[i,num_cell+d] = 1
        
        if d<(num_cell*num_cell)-num_cell-1:
            d = d+1
        
        else:
            d = 1

    if i >num_cell-1:
        A[i,f] = 1
        
        if f<(num_cell*num_cell)-num_cell:
            f = f+1
        
        else:
            f =1
    
    if i<num_cell*num_cell-1:
        for j in range(c-1,c+2):
            A[i,j] = v_arry[v]
            v = v+1
    y = 0
    
    for j in range(c-1,c):
        A[i,j] = v_arry[y]
        v = v+1
        y = y+1
        print(i)
        
        if i<num_cell:
            A[i-1,c-1] = 2*an + aS+ ae + aw + Sp*delv
        
        if (i%num_cell) == 0:
            A[i-1,c-1] = an + aS+ 2*ae + aw + Sp*delv
        
        if ((i-1)%num_cell) == 0:
            A[i-1,c-1] = an + aS+ ae + 2*aw + Sp*delv
        
        if i > (num_cell*num_cell)-num_cell:
            A[i,c] = an + 2*aS+ ae + aw + Sp*delv
        
        if i == num_cell-1:
            A[i-1,c-1] = 2*an + aS+ ae + 2*aw + Sp*delv
        
        if i==(num_cell*num_cell)-(num_cell-1)-1:
            A[i-1,c-1] = an + 2*aS+ 2*ae + aw + Sp*delv
    
print(A)
B = np.zeros(num_cell*num_cell) +20 #20 is the intial condition
print(B)

X = B
T = X
print(T)
T_2D_1 = T.reshape(num_cell,num_cell)
fig, axis = plt.subplots()

pcm = axis.pcolormesh(T_2D_1, cmap=plt.cm.jet, vmin=0, vmax=200)
plt.colorbar(pcm, ax=axis)

for j in range (0,8):
    k = T.copy()

    k[0] = T[0] =(2*north_face_temp + 2*weast_face_temp + k[1] +k[num_cell] )/6
    k[num_cell-1] = T[num_cell-1] = (2*north_face_temp + 2*east_face_temp + k[num_cell-2] + k[2*num_cell-1])/6
    k[(num_cell*num_cell)-num_cell] = T[(num_cell*num_cell)-num_cell] = (2*weast_face_temp + 2*south_face_temp + k[(num_cell*num_cell)-num_cell+1] +k[(num_cell*num_cell)-2*num_cell])/6
    k[-1] = T[-1] = (2*south_face_temp + 2*east_face_temp + k[(num_cell*num_cell)-2] + k[(num_cell*num_cell)-num_cell-1])/6
    
    for i in range(1,num_cell*num_cell-1):
        if i!= num_cell-1:
            if i<num_cell:
                k[i] = (2*north_face_temp + T[i+1] + T[i-1] + T[i+num_cell])/5
                
        if i>(num_cell*num_cell)-num_cell:
            k[i] = (2*south_face_temp +T[i+1] +T[i-1]+T[i-num_cell])/5
       
        if i != num_cell-1:
            if ((i+1)%num_cell)==0:
                k[i] = (2*weast_face_temp + T[i+1] + T[i-1] +T[i+num_cell])/5
       
        if i != (num_cell*num_cell)-num_cell:
            if((i)%num_cell)==0:
                k[i] = (2*east_face_temp + T[i+1] + T[i-1]+T[i+num_cell])/5
        
        if i>num_cell:
            if i < (num_cell*num_cell)-num_cell:
                if((i+1)%num_cell)!=0:
                    if((i)%num_cell)!=0:
                        k[i] = (A[i,i-1]*k[i-1] + A[i,i+1]*k[i+1] + A[i,i+num_cell]*k[i+num_cell] + A[i,i+num_cell]*k[i-num_cell])/A[i,i]
                        
    T = k
    T_2D = T.reshape(num_cell,num_cell)
    print(T_2D)
    pcm.set_array(T_2D)
    axis.set_title("Distribution at t: {:.3f} [s].".format(i))
    plt.pause(0.1)
    staked_array.append(T)
np.savetxt("large_matrix.txt", staked_array, fmt="%.2f", delimiter=", ")

plt.show()