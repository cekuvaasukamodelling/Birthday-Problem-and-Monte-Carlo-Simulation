import time
from montecarlo.sampling import make_rng
from montecarlo.estimators import estimate_pi, estimate_pi_loop

n = 200_000
for name, fn in [("Loop Biasa", estimate_pi_loop), ("Vektorisasi", estimate_pi)]:
    t0 = time.perf_counter()
    result = fn(n, make_rng(1))
    dt = time.perf_counter() - t0
    print(f"{name:12s} pi ~ {result:.5f}   waktu = {dt:.4f} s")