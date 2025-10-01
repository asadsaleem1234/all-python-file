import numpy as np
import matplotlib.pyplot as plt
import math as m
x0 = 1
k = 1 #spring costant or elasticty of material
mass = 1 #mass which is applied to distrub the system
wn = m.sqrt(k/mass)
rev = 360 #360 degree
num_rev= 4
total_angle = num_rev*rev
X = []
for i in range(0,total_angle):
    a = m.radians(i*wn)
    x = (x0/wn)*(np.sin(a)) + x0*np.cos(a)
    print(x)
    X.append(x)
plt.plot(X)
plt.show()