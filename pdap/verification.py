"""Stage-1 deterministic verification (Section 6.10)."""
from __future__ import annotations

import itertools

import numpy as np

from .beam import (BeamConfig, ConstrainedBeamSearch,
                   fill_with_one_step_optimal)
from .core import DISCRETE_LEVELS, K, AssistanceAction


def exhaustive_optimal(hard_check, objective, components, default_level):
    best, best_score = None, -np.inf
    for combo in itertools.product(DISCRETE_LEVELS, repeat=3 * len(components)):
        s, g, o = [0.0] * K, [0.0] * K, [0.0] * K
        for i, k in enumerate(components):
            s[k], g[k], o[k] = combo[3 * i:3 * i + 3]
        action = AssistanceAction(tuple(s), tuple(g), tuple(o))
        if not hard_check(action):
            continue
        sc = objective(action)
        if sc > best_score:
            best, best_score = action, sc
    return best


def verify_beam_against_exhaustive(n_instances: int = 20, seed: int = 0) -> dict:
    rng = np.random.default_rng(seed)
    matches = 0
    gaps = []
    for _ in range(n_instances):
        required = [0, 1]

        def hard(a):
            s, _, _ = a.as_arrays()
            return np.all(s[required] >= 0)

        def obj(a):
            s, g, o = a.as_arrays()
            return float(np.sum(s[required] + 0.5 * g[required] + 0.3 * o[required]))

        beam = ConstrainedBeamSearch(
            config=BeamConfig(beam_width=20, condition="B"),
            hard_constraint_check=hard,
            completion_heuristic=lambda p: fill_with_one_step_optimal(p, (0.5, 0.5, 0.5)),
            objective_fn=obj,
        )
        beam_action = beam.search(required)
        exact_action = exhaustive_optimal(hard, obj, required, (0.5, 0.5, 0.5))
        beam_score = obj(beam_action)
        exact_score = obj(exact_action) if exact_action is not None else -np.inf
        if np.isclose(beam_score, exact_score, atol=1e-6):
            matches += 1
        else:
            gaps.append(exact_score - beam_score)
    return {"match_rate": matches / n_instances,
            "mean_gap": float(np.mean(gaps)) if gaps else 0.0}
