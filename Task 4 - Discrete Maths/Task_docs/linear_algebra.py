import numpy as np
import matplotlib.pyplot as plt

# Create a sequence of numbers going from 0 to 100 in intervals of 0.5
start_val = 0
stop_val = 100
n_samples = 200
X = np.linspace(start_val, stop_val, n_samples)

params = np.array([2, -5])

"""
-----------------
Task 1
------------------

Plot f(x) = P.X, where p is your params
"""

# Compute f(x) = p_0 + p_1 * x directly
p_0, p_1 = params  
y = p_0 + p_1 * X  

# Create the plot
plt.figure(figsize=(8, 6))
plt.plot(X, y, label='f(x) = 2 - 5x', color='blue')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.title('Plot of f(x) = P . X')
plt.grid(True)
plt.legend()
plt.show()