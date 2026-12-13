"""Task generation and performance function."""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from .core import K


@dataclass
class TaskSpec:
    required: np.ndarray
    weights: np.ndarray
    effort: np.ndarray
    outcome_idx: int


@dataclass
class TaskConfig:
    m_min: int = 2
    m_max: int = 4
    effort_budget_min: float = 0.5
    effort_budget_max: float = 1.0


def generate_task(cfg: TaskConfig, rng, outcome_idx=None) -> TaskSpec:
    m = int(rng.integers(cfg.m_min, cfg.m_max + 1))
    required_idx = rng.choice(K, size=m, replace=False)
    q = np.zeros(K, dtype=int)
    q[required_idx] = 1
    w = np.zeros(K)
    w[required_idx] = rng.dirichlet(np.ones(m))
    B = float(rng.uniform(cfg.effort_budget_min, cfg.effort_budget_max))
    e = np.zeros(K)
    e[required_idx] = B / m
    if outcome_idx is None:
        outcome_idx = int(rng.integers(0, 4))
    return TaskSpec(required=q, weights=w, effort=e, outcome_idx=outcome_idx)


def expected_performance(C, task: TaskSpec, action, r_ai) -> float:
    s, _, _ = action.as_arrays()
    return float(np.sum(task.weights * ((1 - s) * C + s * r_ai)))


def realized_performance(C, task: TaskSpec, action, r_ai, rng) -> float:
    s, _, _ = action.as_arrays()
    Y = rng.binomial(1, r_ai).astype(float)
    return float(np.sum(task.weights * ((1 - s) * C + s * Y)))
