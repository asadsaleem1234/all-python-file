import numpy as np

# Parameters
L = 1.0  # Length of the rod
T_base = 100.0  # Temperature at the base (x = 0)
T_end = 50.0  # Temperature at the end (x = L)
nx = 100  # Number of spatial points
learning_rate = 0.01  # Learning rate for gradient descent
epochs = 1000  # Number of training iterations

# Generate training data
x = np.linspace(0, L, nx)  # Spatial coordinates
T_actual = T_base + (T_end - T_base) * (x / L)  # Analytical solution

# Neural network parameters
input_size = 1  # Input: x
hidden_size = 5  # Number of neurons in the hidden layer
output_size = 1  # Output: T(x)

# Initialize weights and biases
W1 = np.random.randn(input_size, hidden_size)  # Input to hidden layer weights
b1 = np.zeros(hidden_size)  # Hidden layer biases
W2 = np.random.randn(hidden_size, output_size)  # Hidden to output layer weights
b2 = np.zeros(output_size)  # Output layer bias

# Activation function (sigmoid)
def sigmoid(x):
    return 1 / (1 + np.exp(-x))

# Derivative of sigmoid
def sigmoid_derivative(x):
    return sigmoid(x) * (1 - sigmoid(x))

# Neural network forward pass
def forward(x):
    hidden_input = np.dot(x, W1) + b1
    hidden_output = sigmoid(hidden_input)
    output = np.dot(hidden_output, W2) + b2
    return output, hidden_output

# Training loop
for epoch in range(epochs):
    # Forward pass
    T_pred, hidden_output = forward(x.reshape(-1, 1))
    
    # Data loss (mean squared error)
    data_loss = np.mean((T_pred - T_actual.reshape(-1, 1))**2)
    
    # Physics loss (penalty for violating d^2T/dx^2 = 0)
    dx = x[1] - x[0]
    dT_dx = np.gradient(T_pred.flatten(), dx)
    d2T_dx2 = np.gradient(dT_dx, dx)
    physics_loss = np.mean(d2T_dx2**2)
    
    # Total loss
    loss = data_loss + physics_loss
    
    # Backpropagation
    # Gradient of data loss w.r.t. output
    d_data_loss = 2 * (T_pred - T_actual.reshape(-1, 1)) / nx
    
    # Gradient of physics loss w.r.t. output
    d_physics_loss = np.zeros_like(T_pred)
    for i in range(1, nx-1):
        d_physics_loss[i] = 2 * (T_pred[i+1] - 2*T_pred[i] + T_pred[i-1]) / dx**2
    d_physics_loss = d_physics_loss / nx
    
    # Total gradient
    d_loss = d_data_loss + d_physics_loss
    
    # Gradient w.r.t. W2 and b2
    dW2 = np.dot(hidden_output.T, d_loss)
    db2 = np.sum(d_loss, axis=0)
    
    # Gradient w.r.t. hidden layer
    d_hidden = np.dot(d_loss, W2.T) * sigmoid_derivative(hidden_output)
    
    # Gradient w.r.t. W1 and b1
    dW1 = np.dot(x.reshape(-1, 1).T, d_hidden)
    db1 = np.sum(d_hidden, axis=0)
    
    # Update weights and biases
    W1 -= learning_rate * dW1
    b1 -= learning_rate * db1
    W2 -= learning_rate * dW2
    b2 -= learning_rate * db2
    
    # Print loss every 100 epochs
    if epoch % 100 == 0:
        print(f"Epoch {epoch}, Loss: {loss}")

# Predict temperature at a new x value
def predict(x_new):
    hidden_input = np.dot(x_new, W1) + b1
    hidden_output = sigmoid(hidden_input)
    output = np.dot(hidden_output, W2) + b2
    return output

# Test the network
x_test = 0.5  # Example x value
T_pred_test = predict(np.array([x_test]))
print(f"Predicted temperature at x = {x_test}: {T_pred_test[0]}")