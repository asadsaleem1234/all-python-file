import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import time

# Define robot parameters
L1 = 2.0  # Length of the first link
L2 = 1.5  # Length of the second link

# Define forward kinematics function
def forward_kinematics(theta1, theta2):
    # Compute position of joint 1
    x1 = L1 * np.cos(theta1)
    y1 = L1 * np.sin(theta1)
    
    # Compute position of joint 2 (end-effector)
    x2 = x1 + L2 * np.cos(theta1 + theta2)
    y2 = y1 + L2 * np.sin(theta1 + theta2)
    
    return (0, 0), (x1, y1), (x2, y2)

# Set up 3D plot
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
ax.set_xlim([-3, 3])
ax.set_ylim([-3, 3])
ax.set_zlim([-3, 3])

# Define motion trajectory
theta1_vals = np.linspace(0, 2*np.pi, 100)  # Joint 1 angles over time
theta2_vals = np.linspace(0, np.pi, 100)    # Joint 2 angles over time

# Loop over the time steps and plot the robot's motion
for theta1, theta2 in zip(theta1_vals, theta2_vals):
    # Clear the plot
    ax.cla()
    ax.set_xlim([-3, 3])
    ax.set_ylim([-3, 3])
    ax.set_zlim([-3, 3])
    
    # Compute forward kinematics
    joint0, joint1, joint2 = forward_kinematics(theta1, theta2)
    
    # Draw the robot in 3D
    ax.plot([joint0[0], joint1[0]], [joint0[1], joint1[1]], [0, 0], color='r', marker='o')
    ax.plot([joint1[0], joint2[0]], [joint1[1], joint2[1]], [0, 0], color='b', marker='o')
    
    # Pause for animation effect
    plt.draw()
    plt.pause(0.05)

# Show the plot
plt.show()
