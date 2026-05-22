import matplotlib.pyplot as plt
import matplotlib.patches as patches


def plot_convergence(histories, title, save_path=None):
    plt.figure(figsize=(8, 5))
    for hist in histories:
        plt.plot(hist, alpha=0.5, linewidth=1)
    plt.xlabel("Iteration")
    plt.ylabel("Best Cmax so far")
    plt.title(title)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=120)
        plt.close()
    else:
        plt.show()


def plot_gantt(assignment, times, n_machines, title, save_path=None):
    jobs_per_machine = [[] for _ in range(n_machines)]
    for j, m in enumerate(assignment):
        jobs_per_machine[m].append(j)

    fig, ax = plt.subplots(figsize=(10, 0.55 * n_machines + 2))
    colors = plt.cm.tab20.colors

    for m_idx, jobs in enumerate(jobs_per_machine):
        start = 0
        for j in jobs:
            rect = patches.Rectangle(
                (start, m_idx - 0.35), times[j], 0.7,
                facecolor=colors[j % len(colors)],
                edgecolor="black", linewidth=0.5)
            ax.add_patch(rect)
            if times[j] >= 8:
                ax.text(start + times[j] / 2, m_idx,
                        f"J{j}", ha="center", va="center", fontsize=7)
            start += times[j]

    total_load = max(sum(times[j] for j in jobs) for jobs in jobs_per_machine)
    ax.set_xlim(0, total_load * 1.02)
    ax.set_ylim(-0.6, n_machines - 0.4)
    ax.set_yticks(range(n_machines))
    ax.set_yticklabels([f"M{i}" for i in range(n_machines)])
    ax.set_xlabel("Time")
    ax.set_title(title)
    ax.grid(True, axis="x", alpha=0.3)
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=120)
        plt.close()
    else:
        plt.show()


def plot_boxplot(results_by_instance, save_path=None):
    labels = list(results_by_instance.keys())
    data = [results_by_instance[k] for k in labels]
    plt.figure(figsize=(9, 5))
    plt.boxplot(data, labels=labels)
    plt.ylabel("Best Cmax")
    plt.title("Distribution of best Cmax across 10 runs")
    plt.xticks(rotation=20)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=120)
        plt.close()
    else:
        plt.show()
