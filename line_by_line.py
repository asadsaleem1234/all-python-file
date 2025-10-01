import numpy as np
import matplotlib.pyplot as plt

staked_array = []
num_cell = 15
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
        
        if (i%num_cell) == 0:
            A[i-1,c-1] = an + aS+ 2*ae + aw + Sp*delv
            A[i-1,c] = 0
        
        if ((i-1)%num_cell) == 0:
            A[i-1,c-1] = an + aS+ ae + 2*aw + Sp*delv
            A[i-1,c-2] = 0

        if i > (num_cell*num_cell)-num_cell:
            A[i,c] = an + 2*aS+ ae + aw + Sp*delv
        
A[0,0] = 6
A[0,-1] = 0
A[num_cell-1,num_cell-1] = 6
A[num_cell-1,num_cell] = 0
A[(num_cell*num_cell)-num_cell,(num_cell*num_cell)-num_cell] =6
A[(num_cell*num_cell)-num_cell,(num_cell*num_cell)-num_cell-1] =0
A[-1,-1] = 6
print(A)

fig, axis = plt.subplots()

pcm = axis.pcolormesh(T, cmap=plt.cm.jet, vmin=0, vmax=100)
plt.colorbar(pcm, ax=axis)

p = np.zeros(num_cell)
q = np.zeros(num_cell)
print(T)
north_face_temp = 2*north_face_temp
south_face_temp = 2*south_face_temp
weast_face_temp = 2*weast_face_temp
east_face_temp = 2*east_face_temp
for iteration in range(0,40):
    rows = 0
    for i in range (0,num_cell):
        for j in range(0,num_cell):
            if (i ==0 ):
                if (j == 0):
                    p[j] = (A[rows,rows+1])/(A[rows,rows])
                    q[j] = (south_face_temp+ weast_face_temp +T[i+1,j])/(A[rows,rows])

                if(j!=0):
                    if (j!=num_cell-1):
                        p[j] = (A[rows,rows+1])/(A[rows,rows]-A[rows,rows-1]*p[j-1])
                        q[j] = (south_face_temp+T[i+1,j]+A[rows,rows-1]*q[j-1])/(A[rows,rows]-A[rows,rows-1]*p[j-1])
                        print(south_face_temp+T[i+1,j]+A[rows,rows-1]*q[j-1])
                    
                    if (j == num_cell-1):
                        p[j] = 0
                        q[j] = (south_face_temp+east_face_temp+T[i+1,j]+A[rows,rows-1]*q[j-1])/(A[rows,rows]-A[rows,rows-1]*p[j-1])
                bw_sbutition = num_cell-2
                T[i,bw_sbutition+1] =  q[bw_sbutition+1]
                for k in range(0,num_cell-1):
                    T[i,bw_sbutition] = p[bw_sbutition]*T[i,bw_sbutition+1] + q[bw_sbutition]
                    
                    bw_sbutition -= 1
            if (i == num_cell-1 ):
                if (j == 0):
                    p[j] = (A[rows,rows+1])/(A[rows,rows])
                    q[j] = (north_face_temp+ weast_face_temp +T[i-1,j])/(A[rows,rows])

                if(j!=0):
                    if (j!=num_cell-1):
                        p[j] = (A[rows,rows+1])/(A[rows,rows]-A[rows,rows-1]*p[j-1])
                        q[j] = (north_face_temp+T[i-1,j]+A[rows,rows-1]*q[j-1])/(A[rows,rows]-A[rows,rows-1]*p[j-1])
                    
                    if (j == num_cell-1):
                        p[j] = 0
                        q[j] = (north_face_temp+east_face_temp+T[i-1,j]+A[rows,rows-1]*q[j-1])/(A[rows,rows]-A[rows,rows-1]*p[j-1])
                bw_sbutition = num_cell-2
                T[i,bw_sbutition+1] =  q[bw_sbutition+1]
                for k in range(0,num_cell):
                    T[i,bw_sbutition] = p[bw_sbutition]*T[i,bw_sbutition+1] + q[bw_sbutition]
                    
                    bw_sbutition -= 1
            if (i != num_cell-1 ):
                if(i!=0):
                    if (j == 0):
                        p[j] = (A[rows,rows+1])/(A[rows,rows])
                        q[j] = (weast_face_temp +T[i-1,j]+ T[i+1,j])/(A[rows,rows])

                    if(j!=0):
                        if (j!=num_cell-1):
                            p[j] = (A[rows,rows+1])/(A[rows,rows]-A[rows,rows-1]*p[j-1])
                            q[j] = (T[i+1,j]+T[i-1,j]+A[rows,rows-1]*q[j-1])/(A[rows,rows]-A[rows,rows-1]*p[j-1])
                        
                        if (j == num_cell-1):
                            p[j] = 0
                            q[j] = ( T[i+1,j]+ east_face_temp+T[i-1,j]+A[rows,rows-1]*q[j-1])/(A[rows,rows]-A[rows,rows-1]*p[j-1])
                    bw_sbutition = num_cell-2
                    T[i,bw_sbutition+1] =  q[bw_sbutition+1]
                    for k in range(0,num_cell):
                        T[i,bw_sbutition] = p[bw_sbutition]*T[i,bw_sbutition+1] + q[bw_sbutition]
                        
                        bw_sbutition -= 1
                print(rows)
            
            rows += 1
    pcm.set_array(T)
    print(T)
    axis.set_title("Distribution at t: {:.3f} [s].".format(i))
    plt.pause(0.1)
    ayesha = T.ravel()
    staked_array.append(ayesha)
np.savetxt("large_matrix.txt", staked_array, fmt="%.2f", delimiter=", ")
plt.show()       
print(p,q)
