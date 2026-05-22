# Generates 5 benchmark instances. Processing times uniform in [10, 100].
# Seeds are fixed so the runs are reproducible.

import os
import random


INSTANCES = [
    # name, n_jobs, n_machines, seed, label
    ("inst1_easy",       20,  3,  11, "Easy"),
    ("inst2_moderate",   50,  5,  22, "Moderate"),
    ("inst3_difficult",  100, 8,  33, "Difficult"),
    ("inst4_difficult",  150, 10, 44, "Difficult"),
    ("inst5_verydiff",   200, 15, 55, "Very Difficult"),
]


def generate_instance(n_jobs, n_machines, p_low=10, p_high=100, seed=None):
    if seed is not None:
        random.seed(seed)
    return [random.randint(p_low, p_high) for _ in range(n_jobs)]


def save_instance(times, n_machines, file_path):
    n_jobs = len(times)
    with open(file_path, "w") as f:
        f.write(f"{n_jobs} {n_machines}\n")
        f.write(" ".join(str(t) for t in times) + "\n")


def load_instance(file_path):
    with open(file_path, "r") as f:
        first = f.readline().split()
        n_jobs = int(first[0])
        n_machines = int(first[1])
        times = [int(x) for x in f.readline().split()]
    assert len(times) == n_jobs
    return times, n_machines


def lower_bound(times, n_machines):
    total = sum(times)
    lb1 = (total + n_machines - 1) // n_machines
    lb2 = max(times)
    return max(lb1, lb2)


if __name__ == "__main__":
    out_dir = os.path.join(os.path.dirname(__file__), "..", "benchmarks")
    out_dir = os.path.abspath(out_dir)
    os.makedirs(out_dir, exist_ok=True)

    print(f"{'Instance':<22}{'n':>5}{'m':>4}{'LB':>8}")
    for name, n, m, seed, diff in INSTANCES:
        times = generate_instance(n, m, seed=seed)
        save_instance(times, m, os.path.join(out_dir, name + ".txt"))
        print(f"{name:<22}{n:>5}{m:>4}{lower_bound(times, m):>8}   ({diff})")
    print(f"\nSaved 5 instances to: {out_dir}")
