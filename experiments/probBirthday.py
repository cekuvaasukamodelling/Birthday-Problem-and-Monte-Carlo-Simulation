"""Jalankan: python -m experiments.birthday"""
from montecarlo.sampling import make_rng
from montecarlo.estimators import estimBirthday_prob
from montecarlo.analysis import exactProbBirthday
from montecarlo.plotting import plot_birthday

rng = make_rng(1)
ns = list(range(1, 81))
sim = [estimBirthday_prob(n, 5000, rng) for n in ns]
exact = [exactProbBirthday(n) for n in ns]

for n in (10, 23, 30, 50, 70):
    print(f"n={n:3d}  Simulasi={sim[n-1]:.3f}  Eksak={exact[n-1]:.3f}")
plot_birthday(ns, sim, exact, "results/birthday.png")