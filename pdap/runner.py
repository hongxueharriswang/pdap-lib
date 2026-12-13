"""Main simulation loop (Appendix A.3)."""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np

from .beam import BeamConfig, ConstrainedBeamSearch, fill_with_one_step_optimal
from .core import purpose_from_scenario
from .daemon import DaemonConfig, PreservationDaemon
from .dynamics import DynamicsParams
from .environment import EnvConfig, PDAEnvironment
from .observation import ObservationConfig
from .policies import (LearningProtection, MaxAutomation, Policy,
                       PolicyContext, PurposeAware, PurposeDependent,
                       UnconstrainedAdaptive, _default_objective,
                       _hard_constraint_shared)
from .predicates import PredicateParams, action_prohibited, performance_purpose_ok
from .tasks import TaskConfig


@dataclass
class RunConfig:
    env: EnvConfig = field(default_factory=EnvConfig)
    dynamics: DynamicsParams = field(default_factory=DynamicsParams)
    obs: ObservationConfig = field(default_factory=ObservationConfig)
    task: TaskConfig = field(default_factory=TaskConfig)
    daemon: DaemonConfig = field(default_factory=DaemonConfig)
    beam: BeamConfig = field(default_factory=BeamConfig)
    seed: int = 0
    policy_name: str = "PDA"


@dataclass
class RunOutcome:
    policy_name: str
    seed: int
    scenario: str
    cumulative_performance_expected: float = 0.0
    cumulative_performance_realized: float = 0.0
    mean_competence: float = 0.0
    final_competence: np.ndarray = None
    preservation_violations: int = 0
    development_obligation_failures: int = 0
    mean_practice: float = 0.0
    mean_assistance_cost: float = 0.0
    constraint_verification_agreement: float = 1.0
    false_permit_rate: float = 0.0
    false_prohibit_rate: float = 0.0


def build_policy(name: str, daemon: PreservationDaemon) -> Policy:
    if name == "MA":
        return MaxAutomation()
    if name == "LP":
        return LearningProtection()
    if name == "PAO":
        return PurposeAware()
    if name == "PDA":
        return PurposeDependent(daemon)
    if name == "UAPO":
        return UnconstrainedAdaptive()
    raise ValueError(f"Unknown policy {name!r}")


def build_beam(cfg: RunConfig, policy: Policy, dynamics, context: PolicyContext):
    predicate_params = PredicateParams()
    purpose = context.purpose

    def hard_constraint(action):
        if not _hard_constraint_shared(action, context, predicate_params):
            return False
        if policy.name in ("PDA", "LP"):
            if not performance_purpose_ok(action, context.mandatory_set):
                return False
            if action_prohibited(action, purpose, context.task.outcome_idx,
                                 declared_learning_requirement=True,
                                 interaction=context.interaction,
                                 params=predicate_params):
                return False
        return True

    def heuristic(partial):
        return fill_with_one_step_optimal(partial, (0.5, 0.5, 0.5))

    return ConstrainedBeamSearch(
        config=cfg.beam, hard_constraint_check=hard_constraint,
        completion_heuristic=heuristic,
        objective_fn=_default_objective(purpose, context, dynamics),
    )


def run_once(cfg: RunConfig) -> RunOutcome:
    rng = np.random.default_rng(cfg.seed)
    env = PDAEnvironment(cfg.env, cfg.dynamics, cfg.obs, cfg.task, rng)
    env.reset()
    daemon = PreservationDaemon(cfg.daemon, cfg.dynamics, rng)
    policy = build_policy(cfg.policy_name, daemon)

    outcome = RunOutcome(policy_name=policy.name, seed=cfg.seed,
                         scenario=cfg.env.scenario)
    perf_exp_cum = 0.0
    perf_real_cum = 0.0
    practice_cum = 0.0
    cost_cum = 0.0
    n_cycles = 0

    for t in range(cfg.env.T):
        purpose = purpose_from_scenario(cfg.env.scenario, t, cfg.env.T)
        env.set_purpose(purpose)
        task = env.sample_task(t)
        ctx = PolicyContext(
            estimate=env.estimator.estimate,
            lower_bound=env.estimator.lower_bound,
            tau=env.tau.copy(),
            purpose=purpose, task=task, interaction=env.interaction,
            t=t, T=cfg.env.T, r_ai=env.sample_r_ai(),
            mandatory_set=env.mandatory_set, dynamics=cfg.dynamics,
            estimator=env.estimator, t_achieve=env.t_achieve,
        )
        beam = build_beam(cfg, policy, cfg.dynamics, ctx)
        try:
            action = policy.select(ctx, beam)
        except RuntimeError:
            # Fallback: no feasible action under constraints; pick null action.
            from .core import AssistanceAction
            action = AssistanceAction.zero()

        if t % cfg.obs.probe_interval == 0:
            env.probe()
        env.propagate_estimate(action, task)
        result = env.apply_action(action, task)
        perf_exp_cum += result["performance_expected"]
        perf_real_cum += result["performance_realized"]
        s, _, _ = action.as_arrays()
        practice_cum += float(np.sum(task.required * task.effort * (1 - s)))
        cost_cum += float(np.sum(s))
        n_cycles += 1

    outcome.cumulative_performance_expected = perf_exp_cum
    outcome.cumulative_performance_realized = perf_real_cum
    outcome.final_competence = env.state.level.copy()
    outcome.mean_competence = float(env.state.level.mean())
    outcome.mean_practice = practice_cum / max(n_cycles, 1)
    outcome.mean_assistance_cost = cost_cum / max(n_cycles, 1)
    return outcome
