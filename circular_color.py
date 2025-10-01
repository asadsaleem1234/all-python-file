import numpy as np
import math as m
import matplotlib.pyplot as plt

north_face_temp =100
south_face_temp = 100
weast_face_temp = 100
east_face_temp = 100

r_outer =  9 #outer radius of the circle
r_inner = 1 #inner radius of the circle
r_diff = r_outer-r_inner 
n_r = 8 #how much number of mech point you need between two r
theta_1 = 1 #angle 1 in radian
theta_2 = 3 # angle 2 in radian
n_theta = 20 #how much angle you want in between
theta_radian = 3

k = ke = kw = kn = ks = 1
delr = delrn = delrs =1
del_theta_e = del_theta_w = 1
del_theta = 0.1
r = np.zeros(r_diff)
A = np.zeros((n_r + n_theta,n_r + n_theta))
change_r = r_inner
for i in range (0,r_diff):
    r[i] = change_r
    change_r = change_r+delr
print(r)
change_theta = theta_1
theta = np.zeros(n_theta)
for i in range(0,n_theta):
    theta[i] = change_theta
    change_theta = change_theta + del_theta
print(theta)

ae = np.zeros(n_r * n_theta)
aw = np.zeros(n_r * n_theta)
an = np.zeros(n_r * n_theta)
aS = np.zeros(n_r * n_theta)
ap = np.zeros(n_r*n_theta)
sc = 0

def B_1 (a):
    b = sc*delr*del_theta*r[a]
    return b
index_cell =0
radius_index = 0
for i in range(0,n_r):
    
    for j in range(0,n_theta):
        if (index_cell % n_theta != 0):
            if ((index_cell+1)% n_theta != 0):
                if (index_cell>= (n_theta-1)):
                    if (index_cell<= (n_theta*n_r - n_theta-1)):
                        print(index_cell,"hey asad")
                        ae[index_cell] = (k*delr)/(r[radius_index]*del_theta)
                        aw[index_cell] = (k*delr)/(r[radius_index] *del_theta)
                        an[index_cell] = (k*del_theta*r[radius_index+1])/(delr)
                        aS[index_cell] = (k*del_theta*r[radius_index-1])/(delr)
                        ap[index_cell] = ae[index_cell] + aw[index_cell] + an[index_cell] + aS[index_cell] + B_1(radius_index)
        if (index_cell % n_theta == 0):
            if (index_cell>= (n_theta-1)):
                    if (index_cell <= (n_theta*n_r - n_theta-1)):
                        aw[index_cell] = 0
                        ae[index_cell] = (k*delr)/(r[radius_index]*del_theta)
                        an[index_cell] = (k*del_theta*r[radius_index+1])/(delr)
                        aS[index_cell] = (k*del_theta*r[radius_index-1])/(delr)
                        ap[index_cell] = ae[index_cell] + 2 + an[index_cell] + aS[index_cell] + B_1(radius_index)
                        print(index_cell,"weast")
        if ((index_cell+1)% n_theta == 0):
            if (index_cell> (n_theta-1)):
                    if (index_cell<= (n_theta*n_r - n_theta-1)):
                        ae[index_cell] = 0
                        aw[index_cell] = (k*delr)/(r[radius_index] *del_theta)
                        an[index_cell] = (k*del_theta*r[radius_index+1])/(delr)
                        aS[index_cell] = (k*del_theta*r[radius_index-1])/(delr)
                        ap[index_cell] = aw[index_cell] + 2 + an[index_cell] + aS[index_cell] + B_1(radius_index)
                        print(index_cell,"east")
        if (index_cell<= (n_theta-1)):
            if (index_cell % n_theta != 0):
                if ((index_cell+1)% n_theta != 0):
                    aS[index_cell] = 0
                    ae[index_cell] = (k*delr)/(r[radius_index]*del_theta)
                    aw[index_cell] = (k*delr)/(r[radius_index] *del_theta)
                    an[index_cell] = (k*del_theta*r[radius_index+1])/(delr)
                    ap[index_cell] = ae[index_cell] + aw[index_cell] + an[index_cell] + 2 + B_1(radius_index)
                    print(index_cell,"south") 
        if (index_cell> (n_theta*n_r - n_theta-1)):
            if (index_cell % n_theta != 0):
                if ((index_cell+1)% n_theta != 0):
                    an[index_cell] = 0
                    ae[index_cell] = (k*delr)/(r[radius_index]*del_theta)
                    aw[index_cell] = (k*delr)/(r[radius_index] *del_theta)
                    aS[index_cell] = (k*del_theta*r[radius_index-1])/(delr)
                    ap[index_cell] = ae[index_cell] + aw[index_cell] + aS[index_cell] + 2 + B_1(radius_index)
                    print(index_cell,"north")
        if (index_cell == 0):
            aw[0] = 0 
            aS[0] = 0
            ae[index_cell] = (k*delr)/(r[radius_index]*del_theta)
            an[index_cell] = (k*del_theta*r[radius_index+1])/(delr)
            ap[index_cell] = ae[index_cell] + 2 + an[index_cell] + 2 + B_1(radius_index)
            print(index_cell,"south weast")
        if (index_cell == n_r*n_theta-1):
            an[-1] = 0
            ae[-1] =0
            aw[index_cell] = (k*delr)/(r[radius_index] *del_theta)
            aS[index_cell] = (k*del_theta*r[radius_index-1])/(delr)
            ap[index_cell] = aw[index_cell] + 2 + aS[index_cell] + 2 + B_1(radius_index)
            print(index_cell,"north east")
        if (index_cell % n_theta == 0):
            if (index_cell >= (n_theta*n_r - n_theta-1)):
                aw[index_cell] = 0
                an[index_cell] = 0
                ae[index_cell] = (k*delr)/(r[radius_index]*del_theta)
                aS[index_cell] = (k*del_theta*r[radius_index-1])/(delr)
                ap[index_cell] = ae[index_cell] + 2 + aS[index_cell] + 2 + B_1(radius_index)
                print(index_cell,"north weast")
        if ((index_cell+1)% n_theta == 0):
            if (index_cell <= (n_theta-1)):
                ae[index_cell] = 0
                aS[index_cell] = 0
                an[index_cell] = (k*del_theta*r[radius_index+1])/(delr)
                aw[index_cell] = (k*delr)/(r[radius_index] *del_theta)
                ap[index_cell] = aw[index_cell] + 2 + an[index_cell] + 2 + B_1(radius_index)
                print(index_cell,"south east")

        index_cell = index_cell+1
    radius_index = radius_index + 1    


print(ae)
print(aw)
print(an)
print(aS)
print(ap)

A_index = 0
A = np.zeros((n_r*n_theta,n_r*n_theta))
for i in range(0,n_r*n_theta):
    for j in range(0,n_r*n_theta):
        if (j == i):
            if (i !=0 ):
                if( i!=(n_r*n_theta-1)):
                    A[i,j] = ap[A_index]
                    A[i,j+1] = ae[A_index]
                    A[i,j-1] = aw[A_index]
        if(i ==0 ):
            if (j==0):
                A[i,j] = ap[A_index]
                A[i,j+1] = ae[A_index]
        if (i == j ):
            if (i == n_r*n_theta-1):
                A[i,j] = ap[A_index]
                A[i,j-1] = aw[A_index]
        if (i >n_theta-1):
            if (j==i):
                A[i,j-n_theta] = aS[A_index]
        if (i<n_r*n_theta-n_theta):
            if(i==j):
                A[i,j+n_theta] = an[A_index]
    A_index = A_index + 1 

np.savetxt("large_matrix.txt", A , fmt="%.1f", delimiter=", ")

print(A)

B = np.zeros(n_r*n_theta) +20 #20 is the intial condition
print(B)

X = B
T = X
print(T)
T_2D_1 = T.reshape(n_r,n_theta)

fig, axis = plt.subplots(subplot_kw={'projection': 'polar'})
num_r = np.linspace(0, n_r, T_2D_1.shape[0] + 1)  # Radius values (we need n_r + 1 points for the boundaries)
num_theta = np.linspace(0, theta_radian, T_2D_1.shape[1] + 1)   # Angle values (from 0 to 2π, n_theta + 1 for boundaries)


    # R, Theta = np.meshgrid(r, theta)

    

pcm = axis.pcolormesh( num_theta,num_r,T_2D_1, cmap=plt.cm.jet, vmin=0, vmax=100, shading='auto')

plt.colorbar(pcm, ax=axis, label="Value")


for j in range (0,200):
    k = T.copy()

    k[0]  =(2*south_face_temp + 2*weast_face_temp + A[0,1]*k[1] + A[0,n_theta]*k[n_theta] )/ A[0,0]
    k[n_theta-1] = (2*south_face_temp + 2*east_face_temp + k[n_theta-2]*A[n_theta-1,n_theta-2] + k[2*n_theta-1]*A[n_theta-1,2*n_theta-1])/A[n_theta-1,n_theta-1]
    k[(n_r*n_theta)-n_theta]  = (2*weast_face_temp + 2*north_face_temp + k[(n_theta*n_r)-n_theta+1]*A[(n_r*n_theta)-n_theta,(n_theta*n_r)-n_theta+1] +k[(n_theta*n_r)-2*n_theta]*A[(n_theta*n_r)-n_theta,(n_theta*n_r)-2*n_theta])/ A[(n_theta*n_r)-n_theta,(n_theta*n_r)-n_theta]
    k[-1] =  (2*north_face_temp + 2*east_face_temp + k[(n_r*n_theta)-2]*A[-1,(n_r*n_theta)-2] + k[(n_theta*n_r)-n_theta-1]*A[-1,(n_theta*n_r)-n_theta-1])/A[-1,-1]

    
    for i in range(0,n_r*n_theta-1):
        
        if i>n_theta-1:
            if i < (n_r*n_theta)-n_theta:
                if((i+1)%n_theta)!=0:
                    if((i)%n_theta)!=0:
                        k[i] = (A[i,i-1]*T[i-1] + A[i,i+1]*T[i+1] + A[i,i+n_theta]*T[i+n_theta] + A[i,i-n_theta]*T[i-n_theta])/A[i,i]
                        print(i,'here temperature')
                        
        if (i < (n_theta-1)):
            if (i % n_theta != 0):
                if ((i+1)% n_theta != 0):
                    k[i] = (2*south_face_temp + A[i,i+1]*T[i+1] + A[i,i-1]*T[i-1] + T[i+n_theta]*A[i,i+n_theta])/A[i,i]
                    print(i,'south temp')
                
        if (i>= ((n_theta*n_r) - n_theta)):
            if (i % n_theta != 0):
                if ((i+1)% n_theta != 0):
                    k[i] = (2*north_face_temp +T[i+1]*A[i,i+1] +T[i-1]*A[i,i-1]+T[i-n_theta]*A[i,i-n_theta])/A[i,i]
                    print(i,'north temp')
       
        if (i % n_theta == 0):
            if (i>= (n_theta-1)):
                    if (i <= (n_r*n_theta - n_theta-1)):
                        if (i !=0):
                            k[i] = (2*weast_face_temp + T[i+1]*A[i,i+1]  + T[i+n_theta]*A[i,i+n_theta] + T[i-n_theta]*A[i,i-n_theta])/A[i,i]

        if ((i+1)%n_theta == 0):                    
            if ((i+1)% n_theta == 0):
                if (i> (n_theta-1)):
                        if (i< (n_r*n_theta - n_theta)):
                            k[i] = (2*east_face_temp  + T[i-1]*A[i,i-1] + T[i+n_theta]*A[i,i+n_theta] + T[i-n_theta]*A[i,i-n_theta])/A[i,i]
                            
    T = k
    T_2D_1 = T.reshape(n_r,n_theta)
    print(T_2D_1)

    num_r = np.linspace(0, n_r, T_2D_1.shape[0] + 1)  # Radius values (we need n_r + 1 points for the boundaries)
    num_theta = np.linspace(0, theta_radian, T_2D_1.shape[1] + 1)   # Angle values (from 0 to 2π, n_theta + 1 for boundaries)


    # R, Theta = np.meshgrid(r, theta)

    

    pcm = axis.pcolormesh( num_theta,num_r,T_2D_1, cmap=plt.cm.jet, vmin=0, vmax=100, shading='auto')

    axis.set_title("Distribution at t: {:.3f} [s].".format(i))
    plt.pause(0.1)


plt.title("Circular Colormap Plot with Radial Layers (100 to 10)")
plt.show()
