"""End-to-end smoke test."""
from pdap import DaemonConfig, RunConfig, run_once


def test_ma_run():
    cfg = RunConfig(seed=0, policy_name="MA")
    cfg.env.T = 5
    out = run_once(cfg)
    assert out.policy_name == "MA"
    assert out.cumulative_performance_expected >= 0
    assert out.final_competence.shape == (6,)


def test_pda_run_fast():
    """Fast PDA run with explicit n_sim override (for CI only)."""
    cfg = RunConfig(seed=0, policy_name="PDA")
    cfg.env.T = 3
    cfg.beam.evaluation_budget = 500
    cfg.daemon = DaemonConfig(n_sim=30)
    out = run_once(cfg)
    assert out.policy_name == "PDA"
    assert out.final_competence.shape == (6,)
