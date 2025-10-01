import numpy as np
import matplotlib.pyplot as plt

# Data array (convert the list to a numpy array)
T_2D_1 = np.array([[100,  55,  10, 50],
                   [100,  55,  10 , 50],
                   [100,  55,  10, 50],
                   [100,  55,  10 , 50],
                   [100,  55,  10, 50],
                   [100,  55,  10 , 50],
                   [100,  55,  10, 50],
                   [100,  55,  10 , 50],
                   [100,  55,  10, 50],
                   [100,  55,  10 , 50]])

# Create the theta values: from 0 to 3 radians divided into 4 sections
theta = np.linspace(0, 2, T_2D_1.shape[1] + 1)  # shape[1] is the number of columns
print(theta)

# Create the radial values: one more than the number of rows in T_2D_1
r = np.linspace(0, 2, T_2D_1.shape[0] + 1)  # shape[0] is the number of rows

# Create a polar plot
fig, axis = plt.subplots(subplot_kw={'projection': 'polar'})

# Use pcolormesh to plot the data in polar coordinates
pcm = axis.pcolormesh(theta, r, T_2D_1, cmap=plt.cm.jet, vmin=0, vmax=100, shading='auto')

# Add a colorbar
plt.colorbar(pcm)

# Show the plot
plt.show()
