"""Essential-learning predicate (Appendix A.7).

The predicate is purpose-dependent: A_L activates the constraint only when
learning outcome l is currently governing the activity.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from .core import K, AssistanceAction, InteractionState, Purpose

LEARNING_OUTCOMES = (
    "algorithm_design", "procedural_implementation",
    "perceptual_diagnosis", "creative_composition",
)

# Table A.1 from the manuscript. Entry L_{l,k} = 1 iff capability k is *targeted
# by* learning outcome l; 0 if it may be necessary to perform the task but is
# not an intended learning outcome.
LEARNING_OUTCOME_MATRIX = np.array([
    [1, 0, 0, 1, 0, 1],   # algorithm_design
    [0, 1, 0, 1, 0, 0],   # procedural_implementation
    [1, 0, 1, 1, 0, 0],   # perceptual_diagnosis
    [0, 0, 0, 1, 0, 1],   # creative_composition
], dtype=int)


@dataclass
class PredicateParams:
    tau_mastery: float = 0.85
    substitution_threshold: float = 0.5


def learning_purpose_activation(purpose: Purpose, outcome_idx: int,
                                declared_learning_requirement: bool) -> int:
    if purpose.p_L == 1.0 and purpose.p_P == 0.0:
        return 1
    if purpose.p_P == 1.0 and purpose.p_L == 0.0:
        return 0
    return 1 if declared_learning_requirement else 0


def substitute(action: AssistanceAction, k: int,
               params: PredicateParams) -> int:
    return int(action.s[k] >= params.substitution_threshold)


def need_practice(interaction: InteractionState) -> int:
    return 0 if interaction.mastered_and_retained() else 1


def essential_learning_predicate(action: AssistanceAction, k: int,
                                 purpose: Purpose, outcome_idx: int,
                                 declared_learning_requirement: bool,
                                 interaction: InteractionState,
                                 params: PredicateParams) -> int:
    A_L = learning_purpose_activation(purpose, outcome_idx,
                                      declared_learning_requirement)
    L = LEARNING_OUTCOME_MATRIX[outcome_idx, k]
    Sub = substitute(action, k, params)
    Need = need_practice(interaction)
    return int(A_L * L * Sub * Need)


def action_prohibited(action: AssistanceAction, purpose: Purpose,
                      outcome_idx: int, declared_learning_requirement: bool,
                      interaction: InteractionState,
                      params: PredicateParams) -> bool:
    for k in range(K):
        if essential_learning_predicate(action, k, purpose, outcome_idx,
                                        declared_learning_requirement,
                                        interaction, params):
            return True
    return False


def has_preservation_mechanism(action: AssistanceAction, mandatory_set) -> bool:
    for k in mandatory_set:
        if action.g[k] > 0 or action.s[k] < 0.5 or action.o[k] > 0:
            return True
    return False


def performance_purpose_ok(action: AssistanceAction, mandatory_set) -> bool:
    if not mandatory_set:
        return True
    if any(action.s[k] >= 0.5 for k in mandatory_set):
        return has_preservation_mechanism(action, mandatory_set)
    return True
