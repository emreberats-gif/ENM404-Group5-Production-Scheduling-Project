import os
import statistics
import csv

from instance_generator import load_instance, lower_bound
from simulated_annealing import simulated_annealing, lpt_initial, makespan
from plotting import plot_convergence, plot_gantt, plot_boxplot


HERE = os.path.dirname(os.path.abspath(__file__))
BENCH_DIR = os.path.abspath(os.path.join(HERE, "..", "benchmarks"))
RESULTS_DIR = os.path.abspath(os.path.join(HERE, "..", "results"))
PLOTS_DIR = os.path.join(RESULTS_DIR, "plots")
os.makedirs(RESULTS_DIR, exist_ok=True)
os.makedirs(PLOTS_DIR, exist_ok=True)


SA_PARAMS = {
    "T0": 200.0,
    "T_min": 0.05,
    "alpha": 0.97,
    "iters_per_T": 80,
    "init": "lpt",
}
N_RUNS = 10


def run_one_instance(name, times, n_machines):
    costs, cpu_times, histories = [], [], []
    best_overall, best_overall_cost = None, float("inf")

    for r in range(N_RUNS):
        res = simulated_annealing(times, n_machines,
                                  seed=1000 + r, **SA_PARAMS)
        costs.append(res["best_cost"])
        cpu_times.append(res["cpu_time"])
        histories.append(res["history"])
        if res["best_cost"] < best_overall_cost:
            best_overall_cost = res["best_cost"]
            best_overall = res["best_sol"]

    lpt_sol = lpt_initial(times, n_machines)
    lpt_cost = makespan(lpt_sol, times, n_machines)

    return {
        "instance": name,
        "n_jobs": len(times),
        "n_machines": n_machines,
        "LB": lower_bound(times, n_machines),
        "LPT": lpt_cost,
        "best": min(costs),
        "worst": max(costs),
        "mean": statistics.mean(costs),
        "std": statistics.pstdev(costs),
        "mean_time": statistics.mean(cpu_times),
        "all_costs": costs,
        "best_sol": best_overall,
        "histories": histories,
    }


def main():
    instance_files = [
        ("inst1_easy.txt",      "Easy"),
        ("inst2_moderate.txt",  "Moderate"),
        ("inst3_difficult.txt", "Difficult"),
        ("inst4_difficult.txt", "Difficult"),
        ("inst5_verydiff.txt",  "Very Difficult"),
    ]

    all_results = []
    cost_dist = {}

    print("Running SA on", len(instance_files), "instances,",
          N_RUNS, "runs each\n")
    print(f"{'Instance':<22}{'n':>5}{'m':>4}{'LB':>8}{'LPT':>8}"
          f"{'Best':>8}{'Mean':>9}{'Std':>8}{'Time(s)':>10}")
    print("-" * 82)

    for fname, diff in instance_files:
        path = os.path.join(BENCH_DIR, fname)
        times, n_machines = load_instance(path)
        name = fname.replace(".txt", "")

        s = run_one_instance(name, times, n_machines)
        all_results.append((s, diff))
        cost_dist[name] = s["all_costs"]

        print(f"{name:<22}{s['n_jobs']:>5}{s['n_machines']:>4}"
              f"{s['LB']:>8}{s['LPT']:>8}{s['best']:>8}"
              f"{s['mean']:>9.2f}{s['std']:>8.2f}"
              f"{s['mean_time']:>10.3f}")

        plot_convergence(
            s["histories"],
            title=f"Convergence - {name} ({diff})",
            save_path=os.path.join(PLOTS_DIR, f"convergence_{name}.png"))

    easy = all_results[0][0]
    easy_times, easy_m = load_instance(os.path.join(BENCH_DIR, "inst1_easy.txt"))
    plot_gantt(easy["best_sol"], easy_times, easy_m,
               title=f"Gantt - inst1_easy (Cmax={easy['best']})",
               save_path=os.path.join(PLOTS_DIR, "gantt_inst1_easy.png"))

    plot_boxplot(cost_dist,
                 save_path=os.path.join(PLOTS_DIR, "boxplot_all.png"))

    csv_path = os.path.join(RESULTS_DIR, "summary.csv")
    with open(csv_path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["instance", "difficulty", "n_jobs", "n_machines",
                    "LB", "LPT", "Best", "Worst", "Mean", "Std",
                    "Gap_vs_LB(%)", "Improvement_vs_LPT(%)", "Mean_Time(s)"])
        for s, diff in all_results:
            gap = 100.0 * (s["best"] - s["LB"]) / s["LB"]
            improv = 100.0 * (s["LPT"] - s["best"]) / s["LPT"]
            w.writerow([s["instance"], diff, s["n_jobs"], s["n_machines"],
                        s["LB"], s["LPT"], s["best"], s["worst"],
                        round(s["mean"], 2), round(s["std"], 2),
                        round(gap, 2), round(improv, 2),
                        round(s["mean_time"], 3)])
    print("\nSummary CSV written to:", csv_path)
    print("Plots saved to:", PLOTS_DIR)


if __name__ == "__main__":
    main()
