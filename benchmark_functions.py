"""Benchmark functions and search-space metadata for the WOA/GWO comparison."""

import numpy as np


def sphere(x):
    x = np.asarray(x, dtype=float)
    return float(np.sum(x ** 2))


def rastrigin(x):
    x = np.asarray(x, dtype=float)
    return float(
        10.0 * x.size
        + np.sum(x ** 2 - 10.0 * np.cos(2.0 * np.pi * x))
    )


def rosenbrock(x):
    x = np.asarray(x, dtype=float)
    return float(np.sum(100.0 * (x[1:] - x[:-1] ** 2) ** 2 + (x[:-1] - 1.0) ** 2))


def ackley(x):
    x = np.asarray(x, dtype=float)
    dim = x.size
    return float(
        -20.0 * np.exp(-0.2 * np.sqrt(np.sum(x ** 2) / dim))
        - np.exp(np.sum(np.cos(2.0 * np.pi * x)) / dim)
        + 20.0
        + np.e
    )


BENCHMARKS = {
    "Sphere": {
        "function": sphere,
        "lb": -100.0,
        "ub": 100.0,
        "optimal_fitness": 0.0,
        "optimal_position": lambda dim: np.zeros(dim),
    },
    "Rastrigin": {
        "function": rastrigin,
        "lb": -5.12,
        "ub": 5.12,
        "optimal_fitness": 0.0,
        "optimal_position": lambda dim: np.zeros(dim),
    },
    "Rosenbrock": {
        "function": rosenbrock,
        "lb": -5.0,
        "ub": 10.0,
        "optimal_fitness": 0.0,
        "optimal_position": lambda dim: np.ones(dim),
    },
    "Ackley": {
        "function": ackley,
        "lb": -32.0,
        "ub": 32.0,
        "optimal_fitness": 0.0,
        "optimal_position": lambda dim: np.zeros(dim),
    },
}
