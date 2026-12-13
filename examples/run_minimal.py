"""Minimal end-to-end run of the PDAP framework."""
from pdap import DaemonConfig, RunConfig, run_once

cfg = RunConfig(seed=0, policy_name="PDA")
cfg.env.T = 20
cfg.env.scenario = "S1"
cfg.beam.condition = "A"
cfg.beam.evaluation_budget = 2000
cfg.daemon.n_sim = 100  # Override the power-calibrated N for a fast example;
                        # use cfg.daemon.n_sim = None for the certified value.

outcome = run_once(cfg)
print(f"Policy:                    {outcome.policy_name}")
print(f"Seed:                      {outcome.seed}")
print(f"Scenario:                  {outcome.scenario}")
print(f"Cumulative perf (expected): {outcome.cumulative_performance_expected:.3f}")
print(f"Mean final competence:      {outcome.mean_competence:.3f}")
print(f"Mean practice:              {outcome.mean_practice:.3f}")
print(f"Mean assistance cost:       {outcome.mean_assistance_cost:.3f}")
