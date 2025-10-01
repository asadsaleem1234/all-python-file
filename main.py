import math as m

alpha = 120
fi = m.radians(alpha)
print(fi)
G2 = (( 1 - 0.25*( 1 - ( 1 - 0.25)*m.cos(fi))*(1-m.cos(fi)))**2  +  ( 0.25*(1 + (1-0.25)*(1-m.cos(fi)))*m.sin(fi))**2)**0.5
print(G2)