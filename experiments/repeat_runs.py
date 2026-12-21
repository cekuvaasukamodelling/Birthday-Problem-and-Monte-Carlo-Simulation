import numpy as np
from montecarlo.sampling import make_rng
from montecarlo.estimators import estimate_pi
from montecarlo.analysis import summarize
from montecarlo.plotting import plot_histogram

# Sebaran hasil
rng = make_rng(7)
values = [estimate_pi(10_000, rng) for _ in range(2000)]
s = summarize(values)
print(f"rata-rata = {s['mean']:.4f}, simpangan baku = {s['std']:.4f}, pengulangan = {s['n']}")
plot_histogram(values, np.pi, "results/perulangan.png")