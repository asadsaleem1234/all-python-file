import numpy as np
import pprint as p

staked_array = []
num_cell = 3
north_face_temp =100
south_face_temp =100
weast_face_temp =100
east_face_temp =100
A = np.zeros([[num_cell*num_cell,num_cell*num_cell]])
X = np.zeros(num_cell*num_cell)


v_arry = [1,4,1]

# d = 0
# f = 0

# for i in  range(0,num_cell*num_cell):
    
#     c = i
#     v = 0
    
#     if i <num_cell*num_cell-num_cell:
#         A[i,num_cell+d] = 1
        
#         if d<(num_cell*num_cell)-num_cell-1:
#             d = d+1
        
#         else:
#             d = 1

#     elif i >num_cell-1:
#         A[i,f] = 1
        
#         if f<(num_cell*num_cell)-num_cell:
#             f = f+1
        
#         else:
#             f =1
    
#     if i<num_cell*num_cell-1:
#         for j in range(c-1,c+2):
#             A[i,j] = v_arry[v]
#             v = v+1
#     y = 0
    
#     for j in range(c-1,c):
#         A[i,j] = v_arry[y]
#         v = v+1
#         y = y+1
#         print(i)
        
#         if i<num_cell:
#             A[i-1,c-1] = 5
        
#         elif (i%num_cell) == 0:
#             A[i-1,c-1] = 5
        
#         elif ((i-1)%num_cell) == 0:
#             A[i-1,c-1] = 5
        
#         elif i > (num_cell*num_cell)-num_cell:
#             A[i,c] = 5
        
#         elif i == num_cell-1:
#             A[i-1,c-1] = 6
        
#         elif i==(num_cell*num_cell)-(num_cell-1)-1:
#             A[i-1,c-1] = 6
    
print(A)
# B = np.zeros(num_cell*num_cell) +20 #20 is the intial condition
# print(B)

# X = B
# T = X
# print(T)
# for j in range (0,13):
#     k = T.copy()

#     k[0] = T[0] =(2*north_face_temp + 2*weast_face_temp + k[1] +k[num_cell] )/6
#     k[num_cell-1] = T[num_cell-1] = (2*north_face_temp + 2*east_face_temp + k[num_cell-2] + k[2*num_cell-1])/6
#     k[(num_cell*num_cell)-num_cell] = T[(num_cell*num_cell)-num_cell] = (2*weast_face_temp + 2*south_face_temp + k[(num_cell*num_cell)-num_cell+1] +k[(num_cell*num_cell)-2*num_cell])/6
#     k[-1] = T[-1] = (2*south_face_temp + 2*east_face_temp + k[(num_cell*num_cell)-2] + k[(num_cell*num_cell)-num_cell-1])/6
#     # print(T)
#     for i in range(1,num_cell*num_cell-1):
#         if i!= num_cell-1:
#             if i<num_cell:
#                 k[i] = (2*north_face_temp + T[i+1] + T[i-1] + T[i+num_cell])/5
                
#         if i>(num_cell*num_cell)-num_cell:
#             k[i] = (2*south_face_temp +T[i+1] +T[i-1]+T[i-num_cell])/5
       
#         if i != num_cell-1:
#             if ((i+1)%num_cell)==0:
#                 k[i] = (2*weast_face_temp + T[i+1] + T[i-1] +T[i+num_cell])/5
       
#         if i != (num_cell*num_cell)-num_cell:
#             if((i)%num_cell)==0:
#                 k[i] = (2*east_face_temp + T[i+1] + T[i-1]+T[i+num_cell])/5
        
#         if i>num_cell:
#             if i < (num_cell*num_cell)-num_cell:
#                 if((i+1)%num_cell)!=0:
#                     if((i)%num_cell)!=0:
#                         k[i] = (A[i,i-1]*k[i-1] + A[i,i+1]*k[i+1] + A[i,i+num_cell]*k[i+num_cell] + A[i,i+num_cell]*k[i-num_cell])/A[i,i]
                        
#     T = k
#     print(T)
    
#     staked_array.append(T)
# np.savetxt("large_matrix.txt", staked_array, fmt="%.2f", delimiter=", ")