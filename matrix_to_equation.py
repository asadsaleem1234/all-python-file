import numpy as np

A = np.array([[2,1],[1,2]])
X = np.array([['x'],['y']])
b = np.array([[6],[6]])
x = str(X[0])
y = str(X[1])

y = 2
x = 2

x = (b[0,0]- A[0,1]*y)/(A[0,0])
y = (b[1,0]- A[1,0]*x)/A[1,1]

print(x)
print(y)