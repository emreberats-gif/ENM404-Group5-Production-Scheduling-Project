# parameter_tuning.py
# Small grid search over key SA parameters on the moderate instance.
# Justifies the parameter choice used in main.py.

import os
import csv
import statistics

from instance_generator import load_instance
from simulated_annealing import simulated_annealing


HERE = os.path.dirname(os.path.abspath(__file__))
BENCH = os.path.abspath(os.path.join(HERE, "..", "benchmarks"))
OUT = os.path.abspath(os.path.join(HERE, "..", "results"))


def tune():
    times, m = load_instance(os.path.join(BENCH, "inst2_moderate.txt"))

    # values to test
    T0_list = [50.0, 200.0, 500.0]
    alpha_list = [0.90, 0.95, 0.97, 0.99]
    iters_list = [50, 80, 120]

    runs_per_combo = 3 

    rows = []
    print(f"{'T0':>6}{'alpha':>8}{'iters':>7}"
          f"{'mean_Cmax':>12}{'std':>8}{'mean_time(s)':>14}")
    for T0 in T0_list:
        for alpha in alpha_list:
            for ipt in iters_list:
                costs = []
                ts = []
                for r in range(runs_per_combo):
                    res = simulated_annealing(
                        times, m,
                        T0=T0, T_min=0.05, alpha=alpha,
                        iters_per_T=ipt, init="lpt",
                        seed=2000 + r,
                    )
                    costs.append(res["best_cost"])
                    ts.append(res["cpu_time"])
                row = {
                    "T0": T0, "alpha": alpha, "iters_per_T": ipt,
                    "mean_Cmax": round(statistics.mean(costs), 2),
                    "std": round(statistics.pstdev(costs), 2),
                    "mean_time": round(statistics.mean(ts), 3),
                }
                rows.append(row)
                print(f"{T0:>6.0f}{alpha:>8.2f}{ipt:>7}"
                      f"{row['mean_Cmax']:>12}{row['std']:>8}"
                      f"{row['mean_time']:>14}")

    # save CSV
    out_path = os.path.join(OUT, "tuning_results.csv")
    os.makedirs(OUT, exist_ok=True)
    with open(out_path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print("\nTuning results saved to:", out_path)

    # best combo
    best = min(rows, key=lambda r: r["mean_Cmax"])
    print("\nBest combo (by mean Cmax):")
    print(best)


if __name__ == "__main__":
    tune()
