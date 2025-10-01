import meshio
import matplotlib.pyplot as plt
import numpy as np
import os


# Define the directory and filename
directory = r"c:\Users\UseR\Desktop"  # Replace with your actual directory path
filename = "dryer4.msh"                # Use your specified .msh file name
file_path = os.path.join(directory, filename)

# Step 3: Load the mesh using meshio
mesh = meshio.read(file_path)

# Extract node coordinates
nodes = mesh.points

# Compute the centroid (center of the mesh)
centroid = np.mean(nodes, axis=0)
print(f"Centroid of the mesh: {centroid}")

# Calculate distances from the origin (0,0)
distances = np.linalg.norm(nodes, axis=1)

# Create a matrix with distances and node information
node_matrix_with_distances = np.column_stack((distances, nodes))
print(node_matrix_with_distances)

# Sort points by their distance from the origin
sorted_nodes = node_matrix_with_distances[np.argsort(node_matrix_with_distances[:, 0])]

# Plot using matplotlib
plt.figure(figsize=(10, 8))

# Connect the points with lines
for i in range(len(sorted_nodes) - 1):
    plt.plot(sorted_nodes[i:i+2, 1], sorted_nodes[i:i+2, 2], color='gray')  # Connect points

# Scatter the original points
plt.scatter(nodes[:, 0], nodes[:, 1], s=50, c='blue', label='Nodes')

# Annotate points according to the specified pattern
x_offset = 0.05  # Offset for moving along the x-axis
y_offset = 0.1   # Offset for moving above the points

current_x = -np.inf  # To track the last x position used for annotation
for idx, (distance, xi, yi) in enumerate(sorted_nodes[:, [0, 1, 2]]):
    if xi > current_x:  # Move to a new x position
        current_x = xi  # Update current_x to the new x coordinate
        plt.annotate(f'{idx + 1}', 
                     xy=(xi, yi), 
                     textcoords='offset points', 
                     xytext=(0, y_offset * 100),  # Annotate above the point
                     ha='center', fontsize=10, color='blue')

    else:  # If current x is the same, go a bit up from the last annotated point
        plt.annotate(f'{idx + 1}', 
                     xy=(xi, yi), 
                     textcoords='offset points', 
                     xytext=(0, y_offset * 100),  # Annotate above the point
                     ha='center', fontsize=10, color='blue')

# Plot the centroid (a single point)
plt.scatter(centroid[0], centroid[1], s=100, c='red', label='Centroid')

plt.legend()
plt.title("Mesh Node Locations and Centroid with Custom Annotations")
plt.xlabel("X Coordinate")
plt.ylabel("Y Coordinate")
plt.grid()
plt.show()