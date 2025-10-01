import numpy as np
n = 3
P = np.zeros((n,n))+20
ue = np.zeros(n)+30
un = np.zeros(n)+40
full = np.zeros((n+n-1,n+n-1))
print(P)
print(ue)
print(un)
print(full)
a = 0
a_1 = 1
for i in range(0,n):
    b = 0
    b_1 = 1
    for j in range(0,n):
        full[a,b] = P[i,j]
        full[a,b_1] = ue[j]
        full[a_1,b] = un[j]
        b = b+2
        if b_1<n-1:
            b_1 = b_1+2
    
    a = a+2
    if a_1<n-1:
        a_1 = a_1+2
print(full)
