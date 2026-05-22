# ENM404 Production Scheduling Project — Group 5

Parallel Machine Scheduling (P||Cmax) solved with Simulated Annealing.

## Files

```
src/
  instance_generator.py   builds the 5 instance files
  simulated_annealing.py  SA implementation
  parameter_tuning.py     grid search over T0, alpha, iters_per_T
  plotting.py             convergence, Gantt, boxplot
  main.py                 runs the full experiment
benchmarks/               5 instance files
results/
  summary.csv             main results table
  tuning_results.csv      tuning grid output
  plots/                  PNG plots
```

## Requirements

Python 3.9+, `matplotlib`.

```
pip install matplotlib
```

## How to run

```
python src/instance_generator.py
python src/parameter_tuning.py
python src/main.py
```

The first command writes the 5 benchmark files. The second runs the
parameter grid search (about half a minute). The third runs SA on all 5
instances, 10 runs each, and writes the summary CSV + plots.

## Results

| Instance         | n   | m  | LB  | LPT | SA Best | Mean   | Std  | Gap (%) | Time (s) |
|------------------|-----|----|-----|-----|---------|--------|------|---------|-----------|
| inst1_easy       | 20  | 3  | 410 | 417 | 410     | 410.00 | 0.00 | 0.00    | 0.048     |
| inst2_moderate   | 50  | 5  | 565 | 566 | 565     | 565.40 | 0.49 | 0.00    | 0.085     |
| inst3_difficult  | 100 | 8  | 717 | 724 | 718     | 718.20 | 0.40 | 0.14    | 0.147     |
| inst4_difficult  | 150 | 10 | 822 | 824 | 823     | 823.40 | 0.49 | 0.12    | 0.208     |
| inst5_verydiff   | 200 | 15 | 740 | 747 | 742     | 743.10 | 0.54 | 0.27    | 0.271     |

Over 10 independent runs per instance.

SA hits the lower bound on the easy and moderate instances and stays
within 0.3 % of LB on the three difficult ones. Standard deviation is at
most 0.54, so the algorithm is very consistent across seeds.

## SA settings

After the tuning study:

```
T0 = 200,  alpha = 0.97,  iters_per_T = 80,  T_min = 0.05
init = LPT  (Longest Processing Time heuristic)
```

## Notes

- Random seeds are fixed in `instance_generator.py` (11/22/33/44/55) and
  in `main.py` (1000..1009 for the 10 SA runs). Running the scripts on a
  fresh machine reproduces the same numbers.
- Instance generation route follows section 15 of the project brief.
- Difficulty labels follow section 16 of the brief.

## References

- Graham, R. L. (1969). Bounds on multiprocessing timing anomalies. SIAM
  Journal on Applied Mathematics, 17(2), 416-429.
- Kirkpatrick, S., Gelatt, C. D., Vecchi, M. P. (1983). Optimization by
  Simulated Annealing. Science, 220(4598), 671-680.
- Pinedo, M. L. (2016). Scheduling: Theory, Algorithms, and Systems
  (5th ed.). Springer.

## Group 5

Emre Berat Selvi, Asilcan Değirmen, Ahmet Eren Karakuş, Mordem Deniz İpekoğlu
