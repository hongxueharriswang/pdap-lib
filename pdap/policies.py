"""The five assistance policies (Section 6.3)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass

import numpy as np

from .beam import BeamConfig, ConstrainedBeamSearch
from .core import K, AssistanceAction, InteractionState, Purpose
from .daemon import PreservationDaemon
from .dynamics import engagement, learning_gain, practice_allocation
from .observation import CapabilityEstimator
from .predicates import (PredicateParams, action_prohibited,
                         performance_purpose_ok)
from .tasks import TaskSpec


@dataclass
class PolicyContext:
    estimate: np.ndarray
    lower_bound: np.ndarray
    tau: np.ndarray
    purpose: Purpose
    task: TaskSpec
    interaction: InteractionState
    t: int
    T: int
    r_ai: np.ndarray
    mandatory_set: set
    dynamics: object
    estimator: CapabilityEstimator
    t_achieve: dict


class Policy(ABC):
    name: str = "base"

    @abstractmethod
    def select(self, ctx: PolicyContext, beam: ConstrainedBeamSearch) -> AssistanceAction:
        ...


def _default_objective(purpose: Purpose, ctx: PolicyContext, dynamics):
    def obj(action: AssistanceAction) -> float:
        s, g, o = action.as_arrays()
        h = practice_allocation(ctx.task.required, ctx.task.effort, s, dynamics)
        m = engagement(h, g, s, dynamics)
        G = learning_gain(ctx.estimate, h, g, m, o, dynamics)
        perf = float(np.sum(ctx.task.weights *
                            ((1 - s) * ctx.estimate + s * ctx.r_ai)))
        intrinsic = float(np.sum((1 - s) * ctx.task.weights))
        return (purpose.p_L * float(np.sum(G))
                + purpose.p_P * perf
                + purpose.p_I * intrinsic)
    return obj


def _hard_constraint_shared(action: AssistanceAction, ctx: PolicyContext,
                            params: PredicateParams) -> bool:
    s, _, _ = action.as_arrays()
    if np.any(s > 1.0):
        return False
    if ctx.mandatory_set:
        for k in ctx.mandatory_set:
            if s[k] >= 1.0 and action.g[k] == 0 and action.o[k] == 0:
                return False
    return True


class MaxAutomation(Policy):
    name = "MA"

    def select(self, ctx, beam):
        s = np.ones(K)
        s[ctx.task.required == 0] = 0.0
        return AssistanceAction(tuple(s), (0.0,) * K, (0.0,) * K)


class LearningProtection(Policy):
    name = "LP"

    def select(self, ctx, beam):
        s = np.zeros(K)
        for k in range(K):
            if ctx.task.required[k] == 0:
                continue
            probe_action = AssistanceAction(
                tuple(np.where(np.arange(K) == k, 0.5, 0.0)),
                (0.0,) * K, (0.0,) * K)
            if ctx.purpose.p_L > 0 and action_prohibited(
                probe_action, ctx.purpose, ctx.task.outcome_idx,
                declared_learning_requirement=True,
                interaction=ctx.interaction, params=PredicateParams()):
                s[k] = 0.0
            else:
                s[k] = 0.5
        g = np.full(K, 0.5)
        o = np.where(s < 0.5, 0.5, 0.0)
        return AssistanceAction(tuple(s), tuple(g), tuple(o))


class PurposeAware(Policy):
    name = "PAO"

    def select(self, ctx, beam):
        return beam.search(list(np.where(ctx.task.required == 1)[0]))


class PurposeDependent(Policy):
    name = "PDA"

    def __init__(self, daemon: PreservationDaemon):
        self.daemon = daemon

    def select(self, ctx, beam):
        required = list(np.where(ctx.task.required == 1)[0])
        candidate = beam.search(required)

        def task_sampler(tt):
            return (np.ones(K, dtype=int), np.full(K, 0.5),
                    ctx.task.weights, ctx.task.outcome_idx)

        def policy_rollout(_c, _t):
            return candidate

        result = self.daemon.certify(
            action=candidate, C=ctx.estimate, tau=ctx.tau,
            mandatory_set=ctx.mandatory_set, t=ctx.t, T=ctx.T,
            t_achieve=ctx.t_achieve, task_sampler=task_sampler,
            policy_rollout=policy_rollout,
        )
        if not result.certified:
            s, g, o = candidate.as_arrays()
            for k in ctx.mandatory_set:
                s[k] = min(s[k], 0.5)
                g[k] = max(g[k], 0.5)
            return AssistanceAction(tuple(s), tuple(g), tuple(o))
        return candidate


class UnconstrainedAdaptive(Policy):
    name = "UAPO"

    def select(self, ctx, beam):
        def obj(action):
            s, _, _ = action.as_arrays()
            return float(np.sum(ctx.task.weights *
                                ((1 - s) * ctx.estimate + s * ctx.r_ai)))
        local = ConstrainedBeamSearch(
            config=beam.cfg, hard_constraint_check=beam.hard,
            completion_heuristic=beam.heuristic, objective_fn=obj,
        )
        return local.search(list(np.where(ctx.task.required == 1)[0]))
