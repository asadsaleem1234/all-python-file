import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

# Generate a dummy 2D matrix with random values
T_2D_1 = np.random.rand(2, 2) * 4  # 2x2 matrix with values from 0 to 4

# Create a figure and axis
fig, axis = plt.subplots()

# Plot the heatmap
pcm = axis.pcolormesh(T_2D_1, cmap=plt.cm.jet, vmin=0, vmax=4)
plt.colorbar(pcm, ax=axis)

# Define coordinates for the triangles in the bottom-right cell
tri1_coords = [[1, 0], [1.5, 0.5], [1, 1]]
tri2_coords = [[1.5, 0.5], [2, 0], [2, 1]]
tri3_coords = [[1, 0], [2, 0], [1.5, 0.5]]
tri4_coords = [[1, 1], [2, 1], [1.5, 0.5]]

# Plot the triangles
tri1 = Polygon(tri1_coords, edgecolor='black', facecolor='none')
tri2 = Polygon(tri2_coords, edgecolor='black', facecolor='none')
tri3 = Polygon(tri3_coords, edgecolor='black', facecolor='none')
tri4 = Polygon(tri4_coords, edgecolor='black', facecolor='none')

# Add the triangles to the plot
axis.add_patch(tri1)
axis.add_patch(tri2)
axis.add_patch(tri3)
axis.add_patch(tri4)

# Set the aspect ratio
axis.set_aspect('equal')

# Display the plot
plt.show()
