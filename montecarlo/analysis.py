import numpy as np

# Galat absolut
def abs_error(estimate, true_value=np.pi):
    return abs(estimate - true_value)

# Rerata dan simpangan baku
def summarize(values):
    v = np.asarray(values, dtype=float)
    return {"mean": v.mean(), "std": v.std(ddof=1), "n": len(v)}

# Tingkat konvergensi log log dengan N
def convergence_rate(ns, errors):
    slope, _ = np.polyfit(np.log10(ns), np.log10(errors), 1)
    return slope

def exactProbBirthday(n_people, n_days=365):
    p_all_diff = 1.0
    for k in range(n_people):
        p_all_diff *= (n_days - k) / n_days
    return 1.0 - p_all_diff