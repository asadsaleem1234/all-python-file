import random
import math

# Initialize neural network parameters
input_neurons = 1
hidden_neurons = 5  # Hidden layer with 5 neurons
output_neurons = 1

# Random weight initialization
weights_input_hidden = [[random.uniform(-1, 1) for _ in range(hidden_neurons)] for _ in range(input_neurons)]
weights_hidden_output = [random.uniform(-1, 1) for _ in range(hidden_neurons)]
bias_hidden = [random.uniform(-1, 1) for _ in range(hidden_neurons)]
bias_output = random.uniform(-1, 1)

# Activation function (ReLU)
def relu(x):
    return max(0, x)

def relu_derivative(x):
    return 1 if x > 0 else 0

# Forward pass
def forward_pass(x):
    hidden_layer = [relu(x * weights_input_hidden[0][i] + bias_hidden[i]) for i in range(hidden_neurons)]
    output = sum(hidden_layer[i] * weights_hidden_output[i] for i in range(hidden_neurons)) + bias_output
    return output, hidden_layer

# Training data
T_base = 100  # Temperature at x = 0
T_end = 50    # Temperature at x = L
L = 10        # Length of the domain
train_x = [i for i in range(L+1)]
train_y = [T_base + ((T_end - T_base) / L) * x for x in train_x]

# Training the network
learning_rate = 0.01
epochs = 1000
for epoch in range(epochs):
    total_error = 0
    for i in range(len(train_x)):
        x = train_x[i]
        target = train_y[i]

        # Forward pass
        output, hidden_layer = forward_pass(x)
        error = output - target
        total_error += error ** 2

        # Backpropagation
        d_output = 2 * error  # Derivative of MSE loss
        d_hidden = [d_output * weights_hidden_output[j] * relu_derivative(hidden_layer[j]) for j in range(hidden_neurons)]

        # Update weights
        for j in range(hidden_neurons):
            weights_hidden_output[j] -= learning_rate * d_output * hidden_layer[j]
            weights_input_hidden[0][j] -= learning_rate * d_hidden[j] * x
            bias_hidden[j] -= learning_rate * d_hidden[j]
        
        bias_output -= learning_rate * d_output
    
    if epoch % 100 == 0:
        print(f'Epoch {epoch}, Error: {total_error}')

# Predict temperature at a new x
x_new = 5  # Example x
predicted_temp, _ = forward_pass(x_new)
print(f'Predicted Temperature at x={x_new}: {predicted_temp}')
