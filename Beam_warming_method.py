# Remember: comments in python are denoted by the pound sign
import numpy                       #here we load numpy
from matplotlib import pyplot      #here we load matplotlib
import time, sys                   #and load some utilities

nx = 121  # try changing this number from 41 to 81 and Run All ... what happens?
dx = 2 / (nx-1)
nt = 80    #nt is the number of timesteps we want to calculate
dt = .16  #dt is the amount of time each timestep covers (delta t)
c = 1      #assume wavespeed of c = 1

u = numpy.zeros(nx)      #numpy function ones()
u[int(.5 / dx):int(1 / dx + 1)] = 2  #setting u = 2 between 0.5 and 1 as per our I.C.s
print(u)

pyplot.plot(numpy.linspace(0, 2, nx), u)


un = numpy.zeros(nx) #initialize a temporary array

for n in range(nt):  #loop for values of n from 0 to nt, so it will run nt times
    un = u.copy() ##copy the existing values of u into un
    for i in range(1, nx-1): ## you can try commenting this line and...
    #for i in range(nx): ## ... uncommenting this line and see what happens!
        u[i] = un[i] - (c * dt / dx)/2 * (3*un[i] - 4*un[i-1] + un[i-2]) + (((c * dt / dx)**2)/2 * (un[i] -2*un[i-1] + un[i-2]))
pyplot.plot(numpy.linspace(0, 2, nx), u)
pyplot.show()