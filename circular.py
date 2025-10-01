import numpy as np
import matplotlib.pyplot as plt
import math as m
for i in range(1,25):
    r = i
    x_1 = np.linspace(r, 0, 90)
    x_2 = np.linspace(0, -r, 90)
    x_3 = np.linspace(-r, 0, 90)
    x_4 = np.linspace(0, r, 90)


    x = np.concatenate((x_1,x_2,x_3,x_4))

    theta = np.zeros(360)
    degre_angle = np.zeros(360)
    for i in range(0,360):
        theta[i] = np.arccos(x[i]/r)
        degre_angle [i] = m.degrees(theta[i])

    print(theta)
    for j in range(180,360):
        degre_angle[j] = (180 - degre_angle[j]) + 180
    print(degre_angle)
    y = r*np.sin(theta)
    for i in range(0,180):
        y[i] = -y[i]
    radian_angle = np.zeros(360)
    for i in range(0,360):
        radian_angle[i] = m.radians(degre_angle[i])

    for i in range(0,360):
        x_value = [0,r*m.cos(radian_angle[i])]
        y_value = [0,r*m.sin(radian_angle[i])]
        plt.plot(x_value,y_value)
    plt.plot(x,y)
plt.show()