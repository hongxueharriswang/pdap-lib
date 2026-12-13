"""Compare all five policies across the five purpose scenarios."""
import numpy as np

from pdap import DaemonConfig, RunConfig, run_once

POLICIES = ["MA", "LP", "PAO", "PDA", "UAPO"]
SCENARIOS = ["S1", "S2", "S3", "S4", "S5"]
SEEDS = range(3)

print(f"{'scenario':<10}{'policy':<6}{'perf':>10}{'comp':>10}{'cost':>10}")
print("-" * 46)
for scenario in SCENARIOS:
    for policy in POLICIES:
        perf, comp, cost = [], [], []
        for seed in SEEDS:
            cfg = RunConfig(seed=seed, policy_name=policy)
            cfg.env.T = 20
            cfg.env.scenario = scenario
            cfg.beam.condition = "A"
            cfg.beam.evaluation_budget = 2000
            cfg.daemon.n_sim = 50
            out = run_once(cfg)
            perf.append(out.cumulative_performance_expected)
            comp.append(out.mean_competence)
            cost.append(out.mean_assistance_cost)
        print(f"{scenario:<10}{policy:<6}{np.mean(perf):>10.2f}"
              f"{np.mean(comp):>10.3f}{np.mean(cost):>10.3f}")
