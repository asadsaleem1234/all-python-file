import numpy as np
import tensorflow as tf
from scipy.linalg import svd, pinv
import matplotlib.pyplot as plt

# Generate synthetic time-series data (Oscillatory system)
np.random.seed(42)
t = np.linspace(0, 10, 100)
x1 = np.sin(2 * np.pi * 0.5 * t)
x2 = np.cos(2 * np.pi * 0.2 * t)
X = np.vstack([x1, x2])  # Data matrix (2 modes)

# Step 1: Apply DMD
X1 = X[:, :-1]  # Snapshot matrix at t
X2 = X[:, 1:]   # Snapshot matrix at t+dt
U, S, Vh = svd(X1, full_matrices=False)  # SVD decomposition
A_tilde = U.T @ X2 @ Vh.T @ np.diag(1/S)  # Low-rank approximation

eigvals, W = np.linalg.eig(A_tilde)  # Eigenvalues and modes
Phi = X2 @ Vh.T @ np.diag(1/S) @ W  # DMD Modes

# Step 2: Train Neural Network to Predict Future DMD Coefficients
X_train = np.real(Vh.T)  # DMD time coefficients as input
y_train = np.real(Phi.T @ X1)  # Future state as output

# Build a simple MLP model
model = tf.keras.Sequential([
    tf.keras.layers.Dense(16, activation='relu', input_shape=(X_train.shape[1],)),
    tf.keras.layers.Dense(8, activation='relu'),
    tf.keras.layers.Dense(y_train.shape[1])
])

model.compile(optimizer='adam', loss='mse')
model.fit(X_train, y_train, epochs=100, verbose=1)

# Step 3: Predict and Reconstruct the System
X_pred = model.predict(X_train)
X_reconstructed = Phi @ X_pred.T

# Plot results
plt.figure(figsize=(8, 5))
plt.plot(t[:-1], X[0, :-1], label='True Signal 1', linestyle='dashed')
plt.plot(t[:-1], X_reconstructed[0, :], label='Predicted Signal 1')
plt.legend()
plt.title("DMD + Neural Network Prediction")
plt.xlabel("Time")
plt.show()
