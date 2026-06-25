import numpy as np
x = np.array([7, 3, 7])     
w = np.array([0.5, 0.2, 0.4])
b = 0.1                      
z = np.dot(x, w) + b
def sigmoid(x):
    return 1 / (1 + np.exp(-x))
output = sigmoid(z)
print("Weighted Sum:", z)
print("Predicted Output:", output)
