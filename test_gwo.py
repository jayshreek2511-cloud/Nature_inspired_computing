import numpy as np
from gwo import GWO


def sphere(x):
    return np.sum(x ** 2)


optimizer = GWO(
    fitness_func=sphere,
    dim=2,
    lb=-10,
    ub=10,
    n_wolves=30,
    max_iter=100,
    seed=42
)

best_pos, best_fit, history = optimizer.optimize()

print("Best Position:", best_pos)
print("Best Fitness:", best_fit)
print("Iterations:", len(history))