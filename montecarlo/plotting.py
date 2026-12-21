import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

# Package untuk font LaTeX
plt.rcParams.update({
    "text.usetex": True,
    "font.family": "serif",
    "font.serif": ["Computer Modern Roman"]
})

def plot_convergence(ns, errors, path):
    plt.figure(figsize=(6, 4))
    plt.loglog(ns, errors, "o-", label="Galat Rata-Rata")
    ref = errors[0] * (np.asarray(ns) / ns[0]) ** -0.5
    plt.loglog(ns, ref, "--", label=r"Acuan $1/\sqrt{N}$")
    plt.xlabel("N (jumlah titik)")
    plt.ylabel("Galat Absolut")
    plt.title("Konvergensi Estimasi $\\pi$")
    plt.legend()
    plt.grid(True, which="both", alpha=0.2)
    plt.tight_layout()
    plt.savefig(path, dpi=300)
    plt.close()

def plot_histogram(values, true_value, path):
    plt.figure(figsize=(6, 4))
    plt.hist(values, bins=40, alpha=0.3)
    plt.axvline(true_value, color="red", linestyle="--", label="Nilai Sebenarnya")
    plt.xlabel("Estimasi")
    plt.ylabel("Frekuensi")
    plt.title("Sebaran Hasil dari Banyak Pengulangan")
    plt.legend()
    plt.tight_layout()
    plt.savefig(path, dpi=100)
    plt.close()

def plot_walk(xy, path):
    plt.figure(figsize=(5, 5))
    plt.plot(xy[:, 0], xy[:, 1], lw=0.45)
    plt.plot(*xy[0], "go", label="Awal")
    plt.plot(*xy[-1], "ro", label="Akhir")
    plt.gca().set_aspect("equal")
    plt.title("Random Walk 2D")
    plt.legend()
    plt.tight_layout()
    plt.savefig(path, dpi=300)
    plt.close()

def plot_birthday(ns, simulated, exact, path):
    plt.figure(figsize=(6, 4))
    plt.plot(ns, exact, "-", label="Eksak")
    plt.plot(ns, simulated, "o", markersize=4, label="Simulasi")
    plt.axhline(0.5, color="gray", linestyle="--", lw=0.8)
    plt.xlabel("Jumlah Orang")
    plt.ylabel("Peluang Ada Hari Lahir Kembar")
    plt.title("Masalah Ulang Tahun Kembar")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(path, dpi=150)
    plt.close()