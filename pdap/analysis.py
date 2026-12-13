"""Analysis utilities: Pareto frontiers and PAO-PDA decomposition."""
from __future__ import annotations

import numpy as np


def pareto_frontier(points: np.ndarray, maximize: np.ndarray) -> np.ndarray:
    n = len(points)
    keep = np.ones(n, dtype=bool)
    for i in range(n):
        for j in range(n):
            if i == j or not keep[i]:
                continue
            j_wins = all(
                points[j, d] >= points[i, d] if maximize[d]
                else points[j, d] <= points[i, d]
                for d in range(points.shape[1])
            )
            j_strictly_better = any(
                points[j, d] > points[i, d] if maximize[d]
                else points[j, d] < points[i, d]
                for d in range(points.shape[1])
            )
            if j_wins and j_strictly_better:
                keep[i] = False
                break
    return np.where(keep)[0]


def decompose_pao_pda(outcomes_pao, outcomes_pda, exact_pda=None):
    pao_mean = float(np.mean(outcomes_pao))
    pda_mean = float(np.mean(outcomes_pda))
    total = pao_mean - pda_mean
    if exact_pda is None:
        return {"total_gap": total, "constraint_component": None,
                "approximation_component": None}
    exact_mean = float(np.mean(exact_pda))
    return {"total_gap": total,
            "constraint_component": pao_mean - exact_mean,
            "approximation_component": exact_mean - pda_mean}
