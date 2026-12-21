import numpy as np
from .sampling import random_unit_steps

# Lintasan yang ditempuh dalam satu walk yang dimulai dari origin
def random_walk_2d(n_steps, rng):
    steps = random_unit_steps(n_steps, rng)
    return np.vstack((np.zeros((1, 2)), np.cumsum(steps, axis=0)))

# Rerata jarak kuadrat
def mean_squared_distance(n_steps, n_walks, rng):
    total = 0.0
    for _ in range(n_walks):
        end = random_walk_2d(n_steps, rng)[-1]
        total += float(end @ end)
    return total / n_walks