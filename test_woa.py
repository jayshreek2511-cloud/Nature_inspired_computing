import numpy as np
from woa import WOA

def sphere(x):
    return np.sum(x ** 2)

optimizer = WOA(
    fitness_func=sphere,
    dim=2,
    lb=-10,
    ub=10,
    n_whales=30,
    max_iter=100
)

best_pos, best_fit, history = optimizer.optimize()

print("Best Position:", best_pos)
print("Best Fitness:", best_fit)
print("Iterations:", len(history))