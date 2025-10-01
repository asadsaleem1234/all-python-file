import math as m
import matplotlib.pyplot as plt

sigma = 0.75
alpha = 1
x = []
for i in range (0,180):
    fi = m.radians(alpha)
    a = ((m.atan(sigma*m.sin(fi))/((1-(sigma**2)/4)+((sigma**2)/4*m.cos(fi))))/(sigma*fi))
    x.append(a)
    alpha = alpha + 1
plt.plot(x)
sigma = 0.5
alpha = 1
y = []
for i in range (0,180):
    fi = m.radians(alpha)
    a = ((m.atan(sigma*m.sin(fi))/((1-(sigma**2)/4)+((sigma**2)/4*m.cos(fi))))/(sigma*fi))
    y.append(a)
    alpha = alpha + 1
plt.plot(y)
sigma = 0.25
alpha = 1
z = []
for i in range (0,180):
    fi = m.radians(alpha)
    a = ((m.atan(sigma*m.sin(fi))/((1-(sigma**2)/4)+((sigma**2)/4*m.cos(fi))))/(sigma*fi))
    z.append(a)
    alpha = alpha + 1
plt.plot(z)
plt.grid()
plt.show()
#always laging error