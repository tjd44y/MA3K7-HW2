import numpy as np
import math
import matplotlib.pyplot as plt
import random as rdm

trials = 10
dim = 5
results = []
num_ones = math.ceil(dim**2 / 2) 
num_zeros = dim**2 - num_ones 
matrix_elements = [1] * (num_ones) + [0] * num_zeros
for trial in range(trials):
    rdm.shuffle(matrix_elements)
    M = np.array(matrix_elements).reshape(dim, dim)
    det = np.linalg.det(M)
    results.append(det)
    print(M)
    print(det)

mybins = np.arange(min(results),max(results)+2)-0.4

plt.hist(results, bins=mybins, density=True, width=0.8)
plt.xticks(np.arange(min(results),max(results)+1))
plt.xlabel("Determinant")
plt.ylabel("Probability")
plt.show()
