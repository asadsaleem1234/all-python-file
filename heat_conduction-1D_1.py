import numpy as np
# row   colum   values
# 0     1       9 
# 0     5       4
# 1     2       6
# 1     6       1
# 2     3       6
# 2     6       1
# 3     6       3
# 4     2       6
row = [0,0,1,1,2,2,3,4]
colum = [1,5,2,6,3,6,6,2]
values  = [9,4,6,1,6,1,3,6]
b  = np.zeros([4,8])
print(b)
for i in range (0,7):
    b[row[i],colum[i]] = values[i] 
print(b)
