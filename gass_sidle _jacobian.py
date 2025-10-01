import math as m
import numpy as np

A = np.array([[2,1],[1,2]])
X = np.array([['x'],['y']])
b = np.array([[6],[6]])
x = str(X[0])
y = str(X[1])
#jaccobi method of iteration
x = 0
y = 0
for i in range(0,15):
    k = x
    x = (b[0,0]- A[0,1]*y)/(A[0,0])
    y = (b[1,0]- A[1,0]*k)/A[1,1]
    print (x,y)