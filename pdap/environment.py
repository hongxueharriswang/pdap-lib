"""MDP environment with latent state and noisy observation."""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from .core import K, AssistanceAction, CapabilityState, InteractionState
from .dynamics import DynamicsParams, transition
from .observation import CapabilityEstimator, ObservationConfig
from .tasks import (TaskConfig, TaskSpec, generate_task,
                    expected_performance, realized_performance)


@dataclass
class EnvConfig:
    T: int = 200
    scenario: str = "S1"
    w_crit: float = 0.5
    r_ai_mean: float = 0.85
    r_ai_concentration: float = 20.0
    h_min: float = 0.1


class PDAEnvironment:
    def __init__(self, cfg: EnvConfig, dynamics: DynamicsParams,
                 obs_cfg: ObservationConfig, task_cfg: TaskConfig, rng):
        self.cfg = cfg
        self.dynamics = dynamics
        self.obs_cfg = obs_cfg
        self.task_cfg = task_cfg
        self.rng = rng
        self.state: CapabilityState = None
        self.tau = np.zeros(K)
        self.interaction = InteractionState()
        self.t = 0
        self.estimator = CapabilityEstimator(obs_cfg, dynamics, rng)
        self.t_achieve = {}
        self._task_buffer = {}

    def reset(self):
        level = np.clip(self.rng.beta(2, 2, size=K), 0.1, 0.9)
        relevance = self.rng.uniform(0.5, 1.0, size=K)
        criticality = self.rng.uniform(0.2, 1.0, size=K)
        self.state = CapabilityState(level, relevance, criticality)
        self.tau = np.zeros(K)
        self.interaction = InteractionState()
        self.t = 0
        self.estimator.initialize(self.state.level)
        self.t_achieve = self._assign_attainment_times()
        self._task_buffer.clear()

    def _assign_attainment_times(self):
        mandatory = self.state.preservation_set(self.cfg.w_crit)
        out = {}
        for j in mandatory:
            out[j] = 0 if self.state.level[j] >= 0.6 else min(self.cfg.T, 50)
        return out

    def sample_task(self, t):
        if t not in self._task_buffer:
            self._task_buffer[t] = generate_task(self.task_cfg, self.rng)
        return self._task_buffer[t]

    def sample_r_ai(self):
        m = self.cfg.r_ai_mean
        c = self.cfg.r_ai_concentration
        a, b = m * c, (1 - m) * c
        return self.rng.beta(a, b, size=K)

    def set_purpose(self, purpose):
        self.interaction.purpose = purpose

    @property
    def mandatory_set(self):
        return self.state.preservation_set(self.cfg.w_crit)

    def apply_action(self, action, task):
        r_ai = self.sample_r_ai()
        perf_exp = expected_performance(self.state.level, task, action, r_ai)
        perf_real = realized_performance(self.state.level, task, action, r_ai,
                                         self.rng)
        C_next, tau_next = transition(self.state.level, self.tau,
                                      task.required, task.effort, action,
                                      self.dynamics, self.rng)
        self.state.level = C_next
        self.tau = tau_next
        if (task.required > 0).sum() > 0:
            if np.mean(action.s[task.required == 1]) < 0.5:
                self.interaction.probes_above_mastery += 1
        self.interaction.prior_assistance = action
        self.interaction.cycle = self.t
        return {"performance_expected": perf_exp,
                "performance_realized": perf_real, "r_ai": r_ai}

    def probe(self):
        self.estimator.probe(self.state.level)

    def propagate_estimate(self, action, task):
        self.estimator.propagate(action, task.required, task.effort)
