import numpy as np
from montecarlo.sampling import make_rng
from montecarlo.estimators import estimate_pi
from montecarlo.analysis import abs_error, convergence_rate
from montecarlo.plotting import plot_convergence

# Dasarnya hanya untuk membandingkan galat estimasi dari pi dan N.
rng = make_rng(67)
ns = [10 ** k for k in range(2, 8)]
errors = []
for n in ns:
    errs = [abs_error(estimate_pi(n, rng)) for _ in range(25)]
    errors.append(np.mean(errs))
    print(f"N=10^{int(np.log10(n))}  galat rata-rata = {errors[-1]:.2e}")
print(f"Kemiringan log-log = {convergence_rate(ns, errors):.3f} (teori: -0.5)")
plot_convergence(ns, errors, "results/konvergensi_pi.png")