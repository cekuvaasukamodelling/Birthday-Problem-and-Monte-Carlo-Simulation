import csv
import numpy as np
from montecarlo.sampling import make_rng
from montecarlo.estimators import firstCollisionTime
from montecarlo.analysis import exactProbBirthday

rng = make_rng(1)
N_TRIALS = 100_000
times = np.array([firstCollisionTime(rng) for _ in range(N_TRIALS)])

ns = np.arange(1, 61)
pmf_sim = np.array([(times == n).mean() for n in ns])
cdf_sim = np.cumsum(pmf_sim)
cdf_exact = np.array([exactProbBirthday(int(n)) for n in ns])
pmf_exact = np.diff(np.concatenate(([0.0], cdf_exact)))

with open("results/distriBirthday.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["n", "P(T=n) sim", "P(T=n) Eksak", "P(T<=n) sim", "P(T<=n) Eksak"])
    for i, n in enumerate(ns):
        w.writerow([n, f"{pmf_sim[i]:.5f}", f"{pmf_exact[i]:.5f}",
                    f"{cdf_sim[i]:.5f}", f"{cdf_exact[i]:.5f}"])

print(f"rata-rata T = {times.mean():.2f}, Median = {np.median(times):.0f}")
print("Tabel tersimpan di results/distriBirthday.csv")