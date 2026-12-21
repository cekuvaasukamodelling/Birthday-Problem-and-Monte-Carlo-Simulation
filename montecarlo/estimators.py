from .sampling import random_points, rnd_birthday
import numpy as np

# Alih-alih pakai looping biasa, gunakan vektorisasi numpy agar lebih optimal dan efisien
def estimate_pi(n, rng):
    pts = random_points(n, rng)
    inside = ((pts[:, 0] ** 2 + pts[:, 1] ** 2) <= 1.0).sum()
    return 4.0 * inside / n

# Ini yang loop biasa
def estimate_pi_loop(n, rng):
    pts = random_points(n, rng)
    inside = 0
    for x, y in pts:
        if x * x + y * y <= 1.0:
            inside += 1
    return 4.0 * inside / n

# Integral f pada selang a-b dengan rerata nilai fungsi di random points
def estimate_integral(f, a, b, n, rng):
    x = a + (b - a) * rng.random(n)
    return (b - a) * f(x).mean()

# Cek apakah terdapat setidaknya dua orang ultah kembar
def has_shared_birthday(birthdays):
    return len(np.unique(birthdays)) < len(birthdays)

# Estimator untuk mencari probabilitas ultah kembar
def estimBirthday_prob(n_people, n_trials, rng, n_days=365):
    hits = 0
    for _ in range(n_trials):
        if has_shared_birthday(rnd_birthday(n_people, rng, n_days)):
            hits += 1
    return hits / n_trials

# Estimator untuk mencari nilai k sampai terdapat kasus ultah kembar
def firstCollisionTime(rng, n_days=365):
    seen = set()
    k = 0
    while True:
        k += 1
        b = int(rng.integers(0, n_days))
        if b in seen:
            return k
        seen.add(b)