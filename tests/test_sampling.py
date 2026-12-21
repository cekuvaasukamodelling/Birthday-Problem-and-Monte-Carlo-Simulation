import numpy as np
from montecarlo.sampling import make_rng, random_points, random_unit_steps

def test_same_seed_same_result():
    a = random_points(100, make_rng(5))
    b = random_points(100, make_rng(5))
    assert np.array_equal(a, b)

def test_points_in_unit_square():
    p = random_points(1000, make_rng(0))
    assert p.shape == (1000, 2) and p.min() >= 0 and p.max() < 1

def test_unit_steps_have_length_one():
    s = random_unit_steps(500, make_rng(0))
    assert np.allclose(np.hypot(s[:, 0], s[:, 1]), 1.0)
