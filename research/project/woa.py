"""
Whale Optimization Algorithm (WOA)
-----------------------------------
Reference:
    Mirjalili, S. & Lewis, A. (2016). The Whale Optimization Algorithm.
    Advances in Engineering Software, 95, 51-67.

Public API
----------
WOA(fitness_func, dim, lb, ub, n_whales, max_iter)
    .optimize()   -> (best_position, best_fitness, fitness_history)
"""

import numpy as np


class WOA:
    """
    Whale Optimization Algorithm.

    Parameters
    ----------
    fitness_func : callable
        Objective function f(x) -> float.  Minimisation is assumed.
    dim : int
        Number of decision variables.
    lb : float or array-like
        Lower bound(s).  Scalar is broadcast to all dimensions.
    ub : float or array-like
        Upper bound(s).  Scalar is broadcast to all dimensions.
    n_whales : int
        Population size (number of search agents).
    max_iter : int
        Maximum number of iterations.
    seed : int or None
        Random seed for reproducibility.
    """

    def __init__(
        self,
        fitness_func,
        dim: int,
        lb,
        ub,
        n_whales: int = 30,
        max_iter: int = 500,
        seed=None,
    ):
        self.fitness_func = fitness_func
        self.dim = dim
        self.lb = np.full(dim, lb, dtype=float)
        self.ub = np.full(dim, ub, dtype=float)
        self.n_whales = n_whales
        self.max_iter = max_iter
        self.rng = np.random.default_rng(seed)

        # Outputs populated after optimize()
        self.best_position: np.ndarray = None
        self.best_fitness: float = np.inf
        self.fitness_history: list[float] = []
        # Full position snapshots at every iteration for animation
        self.position_history: list[np.ndarray] = []

    # ------------------------------------------------------------------
    # Initialisation
    # ------------------------------------------------------------------
    def _init_population(self) -> np.ndarray:
        """Random uniform initialisation within [lb, ub]."""
        return self.lb + self.rng.random((self.n_whales, self.dim)) * (
            self.ub - self.lb
        )

    def _evaluate(self, positions: np.ndarray) -> np.ndarray:
        """Evaluate the fitness of every whale."""
        return np.array([self.fitness_func(p) for p in positions])

    def _clip(self, positions: np.ndarray) -> np.ndarray:
        """Keep whales inside the search space."""
        return np.clip(positions, self.lb, self.ub)

    # ------------------------------------------------------------------
    # Behavioural components
    # ------------------------------------------------------------------
    def _encircling_prey(
        self,
        X: np.ndarray,
        X_best: np.ndarray,
        A: np.ndarray,
        C: np.ndarray,
    ) -> np.ndarray:
        """
        Encircling prey (exploitation).

        D = |C * X_best - X|
        X_new = X_best - A * D
        """
        D = np.abs(C * X_best - X)
        return X_best - A * D

    def _spiral_bubble_net(
        self,
        X: np.ndarray,
        X_best: np.ndarray,
        b: float = 1.0,
    ) -> np.ndarray:
        """
        Spiral bubble-net attacking (exploitation).

        D' = |X_best - X|
        X_new = D' * exp(b*l) * cos(2*pi*l) + X_best
        where l is a random number in [-1, 1].
        """
        D_prime = np.abs(X_best - X)
        l = self.rng.uniform(-1, 1, size=X.shape)  # noqa: E741
        return D_prime * np.exp(b * l) * np.cos(2 * np.pi * l) + X_best

    def _random_search(
        self,
        X: np.ndarray,
        X_rand: np.ndarray,
        A: np.ndarray,
        C: np.ndarray,
    ) -> np.ndarray:
        """
        Random search / exploration (search for prey).

        D = |C * X_rand - X|
        X_new = X_rand - A * D
        """
        D = np.abs(C * X_rand - X)
        return X_rand - A * D

    # ------------------------------------------------------------------
    # Main optimisation loop
    # ------------------------------------------------------------------
    def optimize(self):
        """
        Run the WOA and return (best_position, best_fitness, fitness_history).

        fitness_history[i] is the best fitness found up to iteration i.
        position_history[i] is a copy of the full population at iteration i.
        """
        # --- Initialise ---
        positions = self._init_population()
        fitness = self._evaluate(positions)

        best_idx = np.argmin(fitness)
        self.best_fitness = float(fitness[best_idx])
        self.best_position = positions[best_idx].copy()

        self.fitness_history = []
        self.position_history = []

        # Store snapshot before first iteration (iteration 0 = initial state)
        self.position_history.append(positions.copy())
        self.fitness_history.append(self.best_fitness)

        b = 1.0  # spiral shape constant

        for t in range(1, self.max_iter + 1):
            # Linearly decrease a from 2 to 0
            a = 2.0 - t * (2.0 / self.max_iter)
            # a2 goes from -1 to -2 (used in spiral)
            a2 = -1.0 + t * (-1.0 / self.max_iter)

            new_positions = np.empty_like(positions)

            for i in range(self.n_whales):
                r1 = self.rng.random(self.dim)
                r2 = self.rng.random(self.dim)

                # Coefficient vectors
                A_vec = 2.0 * a * r1 - a   # shape: (dim,)
                C_vec = 2.0 * r2            # shape: (dim,)

                p = self.rng.random()       # probability switch

                if p < 0.5:
                    if np.linalg.norm(A_vec) < 1.0:
                        # ---- Encircling prey ----
                        new_positions[i] = self._encircling_prey(
                            positions[i], self.best_position, A_vec, C_vec
                        )
                    else:
                        # ---- Random search (exploration) ----
                        rand_idx = self.rng.integers(0, self.n_whales)
                        X_rand = positions[rand_idx]
                        new_positions[i] = self._random_search(
                            positions[i], X_rand, A_vec, C_vec
                        )
                else:
                    # ---- Spiral bubble-net ----
                    new_positions[i] = self._spiral_bubble_net(
                        positions[i], self.best_position, b
                    )

            # Clip to bounds
            positions = self._clip(new_positions)

            # Evaluate & update best
            fitness = self._evaluate(positions)
            best_idx = np.argmin(fitness)
            if fitness[best_idx] < self.best_fitness:
                self.best_fitness = float(fitness[best_idx])
                self.best_position = positions[best_idx].copy()

            # Record history
            self.fitness_history.append(self.best_fitness)
            self.position_history.append(positions.copy())

        return self.best_position, self.best_fitness, self.fitness_history


# ---------------------------------------------------------------------------
# Quick smoke-test
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    def sphere(x):
        return float(np.sum(x ** 2))

    woa = WOA(
        fitness_func=sphere,
        dim=2,
        lb=-10,
        ub=10,
        n_whales=30,
        max_iter=200,
        seed=42,
    )
    best_pos, best_fit, history = woa.optimize()

    print(f"Best position : {best_pos}")
    print(f"Best fitness  : {best_fit:.6e}")
    print(f"Iterations    : {len(history)}")
