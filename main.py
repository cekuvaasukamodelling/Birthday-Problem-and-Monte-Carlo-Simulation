import argparse
from montecarlo.sampling import make_rng
from montecarlo.estimators import estimate_pi
from montecarlo.analysis import abs_error
from montecarlo.walks import random_walk_2d
from montecarlo.plotting import plot_walk

def main():
    p = argparse.ArgumentParser(description="Simulasi Monte Carlo")
    sub = p.add_subparsers(dest="cmd", required=True)

    sp = sub.add_parser("pi", help="estimasi pi")
    sp.add_argument("--n", type=int, default=100_000)
    sp.add_argument("--seed", type=int, default=None)

    sw = sub.add_parser("walk", help="random walk 2D")
    sw.add_argument("--steps", type=int, default=1000)
    sw.add_argument("--seed", type=int, default=None)

    args = p.parse_args()
    rng = make_rng(args.seed)
    if args.cmd == "pi":
        est = estimate_pi(args.n, rng)
        print(f"pi ~ {est:.6f}  (galat = {abs_error(est):.2e})")
    else:
        xy = random_walk_2d(args.steps, rng)
        plot_walk(xy, "results/walk.png")
        print("Disimpan: results/walk.png")

if __name__ == "__main__":
    main()