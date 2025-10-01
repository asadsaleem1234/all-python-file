import matplotlib.pyplot as plt
import math as m
sigma = 0.75
x = []
alpha =0
for i in range (0,180):
    fi = m.radians(alpha)
    G2 = (( 1 - sigma*( 1 - ( 1 - sigma)*m.cos(fi))*(1-m.cos(fi)))**2  +  ( sigma*(1 + (1-sigma)*(1-m.cos(fi)))*m.sin(fi))**2)**0.5
    x.append(G2)
    alpha = alpha+1
    print(G2)
y = []
sigma = 0.5
alpha =0
for i in range (0,180):
    fi = m.radians(alpha)
    G2 = (( 1 - sigma*( 1 - ( 1 - sigma)*m.cos(fi))*(1-m.cos(fi)))**2  +  ( sigma*(1 + (1-sigma)*(1-m.cos(fi)))*m.sin(fi))**2)**0.5
    y.append(G2)
    alpha = alpha+1
    print(G2)
z = []
sigma = 0.25
alpha =0
for i in range (0,180):
    fi = m.radians(alpha)
    G2 = (( 1 - sigma*( 1 - ( 1 - sigma)*m.cos(fi))*(1-m.cos(fi)))**2  +  ( sigma*(1 + (1-sigma)*(1-m.cos(fi)))*m.sin(fi))**2)**0.5
    z.append(G2)
    alpha = alpha+1
    print(G2)
sigma = 1.75
c = []
alpha =0
for i in range (0,180):
    fi = m.radians(alpha)
    G2 = (( 1 - sigma*( 1 - ( 1 - sigma)*m.cos(fi))*(1-m.cos(fi)))**2  +  ( sigma*(1 + (1-sigma)*(1-m.cos(fi)))*m.sin(fi))**2)**0.5
    c.append(G2)
    alpha = alpha+1
    print(G2)
b = []
sigma = 1.5
alpha =0
for i in range (0,180):
    fi = m.radians(alpha)
    G2 = (( 1 - sigma*( 1 - ( 1 - sigma)*m.cos(fi))*(1-m.cos(fi)))**2  +  ( sigma*(1 + (1-sigma)*(1-m.cos(fi)))*m.sin(fi))**2)**0.5
    b.append(G2)
    alpha = alpha+1
    print(G2)
a = []
sigma = 1.25
alpha =0
for i in range (0,180):
    fi = m.radians(alpha)
    G2 = (( 1 - sigma*( 1 - ( 1 - sigma)*m.cos(fi))*(1-m.cos(fi)))**2  +  ( sigma*(1 + (1-sigma)*(1-m.cos(fi)))*m.sin(fi))**2)**0.5
    a.append(G2)
    alpha = alpha+1
    print(G2)
# plt.plot(a)
# plt.plot(b)
# plt.plot(c)
plt.plot(y)
plt.plot(x)
plt.plot(z)
plt.grid()
plt.show()