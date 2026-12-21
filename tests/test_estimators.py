import numpy as np
from montecarlo.sampling import make_rng
from montecarlo.estimators import estimate_pi, estimate_pi_loop, estimate_integral
from montecarlo.walks import mean_squared_distance

def test_pi_close_for_large_n():
    assert abs(estimate_pi(1_000_000, make_rng(1)) - np.pi) < 0.01

def test_loop_and_vectorized_agree():
    assert estimate_pi_loop(5000, make_rng(3)) == estimate_pi(5000, make_rng(3))

def test_integral_of_x_squared():
    val = estimate_integral(lambda x: x ** 2, 0, 1, 500_000, make_rng(2))
    assert abs(val - 1 / 3) < 0.01

def test_random_walk_msd_matches_theory():
    msd = mean_squared_distance(100, 2000, make_rng(4))
    assert abs(msd - 100) < 10