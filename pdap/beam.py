"""Constrained beam search with partial-action feasibility (Section 6.6)."""
from __future__ import annotations

import enum
from dataclasses import dataclass, field

import numpy as np

from .core import DISCRETE_LEVELS, K, AssistanceAction


class FeasibilityStatus(enum.Enum):
    PROVEN_INFEASIBLE = "proven_infeasible"
    POTENTIALLY_FEASIBLE = "potentially_feasible"
    FEASIBLE_COMPLETION_FOUND = "feasible_completion_found"


@dataclass
class BeamConfig:
    beam_width: int = 20
    condition: str = "A"
    evaluation_budget: int = 5000
    stabilization_tol: float = 1e-3


@dataclass
class PartialAction:
    s: list = field(default_factory=list)
    g: list = field(default_factory=list)
    o: list = field(default_factory=list)
    assigned: set = field(default_factory=set)
    score: float = -np.inf
    upper_bound: float = np.inf

    def to_action(self) -> AssistanceAction:
        return AssistanceAction(tuple(self.s), tuple(self.g), tuple(self.o))


def fill_with_one_step_optimal(partial: PartialAction,
                               one_step_default: tuple) -> AssistanceAction:
    s, g, o = list(partial.s), list(partial.g), list(partial.o)
    for k in range(K):
        if k not in partial.assigned:
            s[k], g[k], o[k] = one_step_default
    return AssistanceAction(tuple(s), tuple(g), tuple(o))


class ConstrainedBeamSearch:
    def __init__(self, config: BeamConfig, hard_constraint_check,
                 completion_heuristic, objective_fn, upper_bound_fn=None):
        self.cfg = config
        self.hard = hard_constraint_check
        self.heuristic = completion_heuristic
        self.objective = objective_fn
        self.upper_bound = upper_bound_fn
        self._evaluations = 0

    def _feasibility_status(self, partial: PartialAction) -> FeasibilityStatus:
        self._evaluations += 1
        completed = self.heuristic(partial)
        if self.hard(completed):
            return FeasibilityStatus.FEASIBLE_COMPLETION_FOUND
        return FeasibilityStatus.POTENTIALLY_FEASIBLE

    def _expand(self, partial: PartialAction, k: int):
        out = []
        for s in DISCRETE_LEVELS:
            for g in DISCRETE_LEVELS:
                for o in DISCRETE_LEVELS:
                    new_s = partial.s.copy()
                    new_g = partial.g.copy()
                    new_o = partial.o.copy()
                    new_s[k], new_g[k], new_o[k] = s, g, o
                    out.append(PartialAction(new_s, new_g, new_o,
                                             set(partial.assigned) | {k}))
        return out

    def search(self, required_components) -> AssistanceAction:
        beam = [PartialAction([0.0] * K, [0.0] * K, [0.0] * K, set())]
        for k in required_components:
            expanded = []
            for partial in beam:
                for candidate in self._expand(partial, k):
                    if self.cfg.condition == "A" and \
                       self._evaluations >= self.cfg.evaluation_budget:
                        return self._best_complete(beam)
                    status = self._feasibility_status(candidate)
                    if status == FeasibilityStatus.PROVEN_INFEASIBLE:
                        continue
                    completed = self.heuristic(candidate)
                    candidate.score = self.objective(completed)
                    if self.upper_bound is not None:
                        candidate.upper_bound = self.upper_bound(candidate)
                    expanded.append(candidate)
            expanded.sort(key=lambda c: c.score, reverse=True)
            beam = expanded[:self.cfg.beam_width]
        finalists = []
        for partial in beam:
            completed = self.heuristic(partial)
            if self.hard(completed):
                finalists.append((self.objective(completed), completed))
        if not finalists:
            raise RuntimeError("No feasible complete action found")
        finalists.sort(key=lambda x: x[0], reverse=True)
        return finalists[0][1]

    def _best_complete(self, beam):
        best, best_score = None, -np.inf
        for partial in beam:
            completed = self.heuristic(partial)
            if self.hard(completed):
                sc = self.objective(completed)
                if sc > best_score:
                    best, best_score = completed, sc
        if best is None:
            raise RuntimeError("Budget exhausted with no feasible completion")
        return best
