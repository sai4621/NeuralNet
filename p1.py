import numpy as np

inputs = [[1.2, 5.1, 2.1],
          [2.1, 8.7, 1.2],
          [3.9, 1.2, 3.2]]

class Layer_Dense:
    def __init__(self, n_inputs, n_neurons):
        self.weights = 0.10 * np.random.randn(n_inputs, n_neurons)
        self.biases = np.zeros((1, n_neurons))
    def forward(self, inputs):
        self.output = np.dot(inputs, self.weights) + self.biases
        
        

