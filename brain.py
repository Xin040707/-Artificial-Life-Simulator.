
import numpy as np
import copy

class Brain:
    def __init__(self):
        # Input layer -> hidden layer (8 neurons)
        self.W1 = np.random.randn(8, 3)
        self.b1 = np.zeros(8)

        # Hidden layer -> output layer (2 neurons)
        self.W2 = np.random.randn(2, 8)
        self.b2 = np.zeros(2)

    def think(self, inputs):
        x = np.array(inputs)

        hidden = np.tanh(self.W1 @ x + self.b1)
        output = np.tanh(self.W2 @ hidden + self.b2)

        return output

    def reproduce(self):
        child = copy.deepcopy(self)

        # Mutate the offspring's weights and biases
        child.W1 += np.random.randn(8, 3) * 0.05
        child.b1 += np.random.randn(8) * 0.05
        child.W2 += np.random.randn(2, 8) * 0.05
        child.b2 += np.random.randn(2) * 0.05

        return child

    def save(self, file_name):
        np.savez(
            file_name,
            W1 = self.W1,
            b1 = self.b1,
            W2 = self.W2,
            b2 = self.b2
        )

    def load(self, file_name):
        with np.load(file_name, allow_pickle= False) as data:
            self.W1 = data["W1"].copy()
            self.b1 = data["b1"].copy()
            self.W2 = data["W2"].copy()
            self.b2 = data["b2"].copy()
