import numpy as np
import time


class GWO:

    def __init__(
        self,
        fitness_func,
        dim,
        lb,
        ub,
        n_wolves=30,
        max_iter=100,
        seed=None
    ):

        self.fitness_func = fitness_func
        self.dim = dim
        self.lb = lb
        self.ub = ub
        self.n_wolves = n_wolves
        self.max_iter = max_iter

        self.rng = np.random.default_rng(seed)

        self.alpha_pos = np.zeros(dim)
        self.beta_pos = np.zeros(dim)
        self.delta_pos = np.zeros(dim)

        self.alpha_score = float("inf")
        self.beta_score = float("inf")
        self.delta_score = float("inf")

        self.convergence = []
        self.position_history = []

    def evaluate(self, position):
        return self.fitness_func(position)
    def initialize_wolves(self):

        wolves = self.rng.uniform(
            self.lb,
            self.ub,
            size=(self.n_wolves, self.dim)
        )

        return wolves
    def update_leaders(self, wolves):
        self.alpha_score = float("inf")
        self.beta_score = float("inf")
        self.delta_score = float("inf")

        for wolf in wolves:

            fitness = self.evaluate(wolf)

            if fitness < self.alpha_score:

                self.delta_score = self.beta_score
                self.delta_pos = self.beta_pos.copy()

                self.beta_score = self.alpha_score
                self.beta_pos = self.alpha_pos.copy()

                self.alpha_score = fitness
                self.alpha_pos = wolf.copy()

            elif fitness < self.beta_score:

                self.delta_score = self.beta_score
                self.delta_pos = self.beta_pos.copy()

                self.beta_score = fitness
                self.beta_pos = wolf.copy()

            elif fitness < self.delta_score:

                self.delta_score = fitness
                self.delta_pos = wolf.copy()

    def update_positions(self, wolves, iteration):

        a = 2 - iteration * (2 / self.max_iter)

        for i in range(self.n_wolves):

            r1 = self.rng.random(self.dim)
            r2 = self.rng.random(self.dim)

            A1 = 2 * a * r1 - a
            C1 = 2 * r2

            D_alpha = abs(C1 * self.alpha_pos - wolves[i])
            X1 = self.alpha_pos - A1 * D_alpha

            r1 = self.rng.random(self.dim)
            r2 = self.rng.random(self.dim)

            A2 = 2 * a * r1 - a
            C2 = 2 * r2

            D_beta = abs(C2 * self.beta_pos - wolves[i])
            X2 = self.beta_pos - A2 * D_beta

            r1 = self.rng.random(self.dim)
            r2 = self.rng.random(self.dim)

            A3 = 2 * a * r1 - a
            C3 = 2 * r2

            D_delta = abs(C3 * self.delta_pos - wolves[i])
            X3 = self.delta_pos - A3 * D_delta

            wolves[i] = (X1 + X2 + X3) / 3

        wolves = np.clip(wolves, self.lb, self.ub)

        return wolves

    def optimize(self):

        start_time = time.time()

        wolves = self.initialize_wolves()

        for iteration in range(self.max_iter):

            self.update_leaders(wolves)

            self.convergence.append(self.alpha_score)

            self.position_history.append(wolves.copy())

            wolves = self.update_positions(wolves, iteration)

        self.update_leaders(wolves)

        self.convergence.append(self.alpha_score)
        self.position_history.append(wolves.copy())

        self.execution_time = time.time() - start_time

        return (
            self.alpha_pos,
            self.alpha_score,
            self.convergence
        )
    