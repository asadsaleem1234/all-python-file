import os
import meshio
import matplotlib.pyplot as plt
import numpy as np

# Define the directory and filename
directory = r"c:\Users\UseR\Desktop"  # Replace with your actual directory path
filename = "dryer4.msh"                # Use your specified .msh file name
file_path = os.path.join(directory, filename)

# Load the mesh using meshio
mesh = meshio.read(file_path)

# Extract node coordinates
nodes = mesh.points
node_matrix = nodes

# Create a matrix where each row is [index, x, y]
# The index starts from 0 to n-1 for n nodes
# node_matrix = np.column_stack((np.arange(len(nodes)), nodes))

# # Print the node matrix
# print("Node Index Matrix (Index, X, Y):")
print(node_matrix)


sorted_A = node_matrix[np.lexsort((node_matrix[:, 1], node_matrix[:, 0]))]
# sort_matrix = np.sort(A,axis=1)
print(sorted_A)
        

# Simple 2D plot of node positions (assuming a 2D mesh)
x, y = sorted_A[:, 0], sorted_A[:, 1]

# Plot using matplotlib
plt.figure(figsize=(8, 6))

plt.scatter(x, y ,s=5, c='blue')
# Plot the centroid (a single point)
plt.show()
