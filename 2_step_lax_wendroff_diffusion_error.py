import matplotlib.pyplot as plt
import math as m
sigma = 0.8
x = []
alpha =0
for i in range (0,180):
    fi = m.radians(alpha)
    G2 = (((1-(sigma**2)/4)+((sigma**2)/4*m.cos(fi)))**2 -(sigma*m.sin(fi))**2)**0.5
    x.append(G2)
    alpha = alpha+1
    print(G2)
y = []
sigma = 0.5
alpha =0
for i in range (0,180):
    fi = m.radians(alpha)
    G2 = ((1-(sigma**2)/4-((sigma**2)/4*m.cos(2*fi)))**2 -(sigma*m.sin(fi))**2)**0.5
    y.append(G2)
    alpha = alpha+1
    print(G2)
z = []
sigma = 0.25
alpha =0
for i in range (0,180):
    fi = m.radians(alpha)
    G2 = ((1-(sigma**2)/4-((sigma**2)/4*m.cos(2*fi)))**2 -(sigma*m.sin(fi))**2)**0.5
    z.append(G2)
    alpha = alpha+1
    print(G2)
plt.plot(y)
plt.plot(x)
plt.plot(z)
plt.grid()
plt.show()