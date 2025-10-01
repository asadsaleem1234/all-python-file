import numpy as np
import matplotlib.pyplot as plt

staked_array = []
num_cell = 3
north_face_temp =100
south_face_temp = 100
weast_face_temp = 100
east_face_temp = 100

A = np.zeros((num_cell*num_cell,num_cell*num_cell))
X = np.zeros(num_cell*num_cell)
A_mature = np.zeros((num_cell*num_cell,num_cell*num_cell+3))
T = np.zeros((num_cell,num_cell)) + 20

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
            A_mature[i-1,-1] = 2*north_face_temp
        
        if (i%num_cell) == 0:
            A[i-1,c-1] = an + aS+ 2*ae + aw + Sp*delv
            A[i-1,c] = 0
            A_mature[i-1,-1] = 2*weast_face_temp
        
        if ((i-1)%num_cell) == 0:
            A[i-1,c-1] = an + aS+ ae + 2*aw + Sp*delv
            A[i-1,c-2] = 0
            A_mature[i-1,-1] = 2*south_face_temp

        if i > (num_cell*num_cell)-num_cell:
            A[i,c] = an + 2*aS+ ae + aw + Sp*delv
            A_mature[i,-1] = 2*south_face_temp
        
A[0,0] = 6
A_mature[0,-1] = 2*north_face_temp + 2*weast_face_temp
A[0,-1] = 0
A[num_cell-1,num_cell-1] = 6
A[num_cell-1,num_cell] = 0
A_mature[num_cell-1,-1] = 2*north_face_temp + 2*east_face_temp
A[(num_cell*num_cell)-num_cell,(num_cell*num_cell)-num_cell] =6
A[(num_cell*num_cell)-num_cell,(num_cell*num_cell)-num_cell-1] =0
A_mature[((num_cell*num_cell)-num_cell),-1] = 2*south_face_temp + 2*weast_face_temp
A[-1,-1] = 6
A_mature[-1,-1] = 2*south_face_temp+2*east_face_temp
print(A)

for i in range(0,num_cell*num_cell):
    for j in range(0,num_cell*num_cell):
        A_mature[i,j+1] = A[i,j]
print(A_mature,'A-mature')

fig, axis = plt.subplots()

pcm = axis.pcolormesh(T, cmap=plt.cm.jet, vmin=0, vmax=100)
plt.colorbar(pcm, ax=axis)

p = np.zeros(num_cell)
q = np.zeros(num_cell)
alisha = 1
zoha = 0
for l in range(0,7):
    k = T.copy()
    alisha = 1
    zoha = 0
    for j in range(0,num_cell):
        p = np.zeros(num_cell)
        q = np.zeros(num_cell)
        if j == 0:
            for i in range(0,num_cell):
                p[i] = (A_mature[zoha,alisha+1])/((A_mature[zoha,alisha]) - (A_mature[zoha,alisha-1]*p[i-1]))
                q[i] = ((A_mature[zoha,-1]+k[j,i]) +A_mature[zoha,alisha-1]*q[i-1])/((A_mature[zoha,alisha]) - (A_mature[zoha,alisha-1]*p[i-1]))
                alisha = alisha+1
                zoha = zoha +1
            
        if j!=0 and j!= num_cell-1:
            for i in range(0,num_cell):
                p[i] = (A_mature[zoha,alisha+1])/((A_mature[zoha,alisha]) - (A_mature[zoha,alisha-1]*p[i-1]))
                q[i] = ((A_mature[zoha,-1]+k[j+1,i]+k[j-1,i]) +A_mature[zoha,alisha-1]*q[i-1])/((A_mature[zoha,alisha]) - (A_mature[zoha,alisha-1]*p[i-1]))
                alisha = alisha+1
                zoha = zoha +1
        if j == num_cell-1:
            for i in range(0,num_cell):
                p[i] = (A_mature[zoha,alisha+1])/((A_mature[zoha,alisha]) - (A_mature[zoha,alisha-1]*p[i-1]))
                q[i] = ((A_mature[zoha,-1]+k[j-1,i]) +A_mature[zoha,alisha-1]*q[i-1])/((A_mature[zoha,alisha]) - (A_mature[zoha,alisha-1]*p[i-1]))
                alisha = alisha+1
                zoha = zoha +1
        print(p)
        print(q)
        azka = num_cell-1
        for i in range(0,num_cell):
            if azka ==num_cell-1:
                T[j,azka] = q[azka]
            else:
                T[j,azka] = p[azka]*T[j,azka+1] +q[azka]
            azka = azka-1
        print(T)
    pcm.set_array(T)
    axis.set_title("Distribution at t: {:.3f} [s].".format(i))
    plt.pause(0.1)
    ayesha = T.ravel()
    staked_array.append(ayesha)
np.savetxt("large_matrix.txt", staked_array, fmt="%.2f", delimiter=", ")
plt.show()