#TDMA
import numpy as np

row = int(input("enter the number of rows"))
colum = int(input("enter the number of colum: "))
a = np.zeros((row,colum+1))
B = np.zeros(colum)
X = np.zeros(colum)

for I in range(0,row):
    for J in range(0,colum):
        A = int(input("enter any number: "))
        a[I,J] = A

for y in range(0,row):
    U = int(input("enter value of b"))
    B[y] = U
print(B)
for K in range(0,row):
    a[K,colum] = B[K]
print(a)

c = np.zeros((3,4))

for k in range(0,2):
    for i in range(0,2-k):
        for j in range(0,4):
            b = a[i+k+1,j] - a[0+k,j]*((a[i+k+1,0+k])/a[0+k,0+k])
            print(b)
            c[i+k,j] = b
    a[1] = c[0]
    a[2] = c[1]
    a[3] = c[2]
    a[4] = c[3]
print(a)
v = colum-1
for j in range(0,row):
    b =0
    for i in range(0,colum):
        c = a[v,i]*X[i]
        b = b+c
        c = b
    X[v] = (a[v,colum]-b)/a[v,v]
    v -= 1
print(X)