import numpy as np

def sigmoid(x):
    return np.vectorize(lambda a: 1 / (1+np.exp(-a)))(np.array(x))