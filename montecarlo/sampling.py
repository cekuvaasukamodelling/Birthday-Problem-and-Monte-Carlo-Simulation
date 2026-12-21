import numpy as np

# Generator
def make_rng(seed=None):
    return np.random.default_rng(seed)

# Number
def random_points(n, rng):
    return rng.random((n, 2))

# Untuk langkah dengan modulus 1 ke segala arah
def random_unit_steps(n_steps, rng):
    angles = rng.uniform(0.0, 2.0 * np.pi, n_steps)
    return np.column_stack((np.cos(angles), np.sin(angles)))

# Probabilitas ulang tahun kembar ( sampling )
def rnd_birthday(n_people, rng, n_days=365):
    return rng.integers(0, n_days, n_people)