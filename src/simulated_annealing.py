# Simulated Annealing for P||Cmax.

import math
import random
import time


def machine_loads(assignment, times, n_machines):
    loads = [0] * n_machines
    for j, m in enumerate(assignment):
        loads[m] += times[j]
    return loads


def makespan(assignment, times, n_machines):
    return max(machine_loads(assignment, times, n_machines))


def lpt_initial(times, n_machines):
    # Longest Processing Time first
    order = sorted(range(len(times)), key=lambda j: -times[j])
    assignment = [0] * len(times)
    loads = [0] * n_machines
    for j in order:
        m = loads.index(min(loads))
        assignment[j] = m
        loads[m] += times[j]
    return assignment


def random_initial(times, n_machines):
    return [random.randrange(n_machines) for _ in range(len(times))]


def neighbour_shift(assignment, times, n_machines):
    new = assignment[:]
    loads = machine_loads(new, times, n_machines)
    busiest = loads.index(max(loads))
    candidates = [j for j in range(len(new)) if new[j] == busiest]
    if not candidates:
        return new
    j = random.choice(candidates)
    other = random.randrange(n_machines)
    while other == busiest:
        other = random.randrange(n_machines)
    new[j] = other
    return new


def neighbour_swap(assignment, times, n_machines):
    new = assignment[:]
    n = len(new)
    for _ in range(20):
        a = random.randrange(n)
        b = random.randrange(n)
        if new[a] != new[b]:
            new[a], new[b] = new[b], new[a]
            return new
    return new


def get_neighbour(assignment, times, n_machines):
    if random.random() < 0.7:
        return neighbour_shift(assignment, times, n_machines)
    return neighbour_swap(assignment, times, n_machines)


def simulated_annealing(times, n_machines,
                        T0=100.0, T_min=0.01, alpha=0.995,
                        iters_per_T=100, max_iter=None,
                        seed=None, init="lpt", track_history=True):
    if seed is not None:
        random.seed(seed)

    if init == "lpt":
        current = lpt_initial(times, n_machines)
    else:
        current = random_initial(times, n_machines)

    current_cost = makespan(current, times, n_machines)
    best = current[:]
    best_cost = current_cost

    T = T0
    history = [best_cost]
    start = time.time()
    it = 0

    while T > T_min:
        for _ in range(iters_per_T):
            it += 1
            cand = get_neighbour(current, times, n_machines)
            cand_cost = makespan(cand, times, n_machines)
            delta = cand_cost - current_cost

            if delta < 0:
                current = cand
                current_cost = cand_cost
                if cand_cost < best_cost:
                    best = cand[:]
                    best_cost = cand_cost
            else:
                prob = math.exp(-delta / T) if T > 0 else 0.0
                if random.random() < prob:
                    current = cand
                    current_cost = cand_cost

            if track_history:
                history.append(best_cost)

            if max_iter is not None and it >= max_iter:
                T = T_min
                break

        T *= alpha

    return {
        "best_sol": best,
        "best_cost": best_cost,
        "history": history,
        "cpu_time": time.time() - start,
        "iterations": it,
    }


if __name__ == "__main__":
    times = [random.randint(10, 100) for _ in range(30)]
    res = simulated_annealing(times, 4, seed=1)
    print("Best Cmax:", res["best_cost"])
    print("CPU time :", round(res["cpu_time"], 3), "s")
    print("Iters    :", res["iterations"])
