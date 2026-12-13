"""Tests for the essential-learning predicate."""
import numpy as np

from pdap import (K, LEARNING_OUTCOME_MATRIX, AssistanceAction,
                  InteractionState, Purpose, action_prohibited,
                  learning_purpose_activation, need_practice)


def test_learning_purpose_activation_pure_learning():
    assert learning_purpose_activation(Purpose(1, 0, 0), 0, False) == 1


def test_learning_purpose_activation_pure_performance():
    assert learning_purpose_activation(Purpose(0, 1, 0), 0, True) == 0


def test_learning_purpose_activation_mixed():
    assert learning_purpose_activation(Purpose(0.5, 0.5, 0), 0, True) == 1
    assert learning_purpose_activation(Purpose(0.5, 0.5, 0), 0, False) == 0


def test_learning_outcome_matrix_shape():
    assert LEARNING_OUTCOME_MATRIX.shape == (4, K)
    assert LEARNING_OUTCOME_MATRIX.dtype == int


def test_need_practice_requires_transfer_and_retention():
    s = InteractionState(probes_above_mastery=2, transfer_passed=False,
                         retention_passed=False)
    assert need_practice(s) == 1
    s.transfer_passed = True
    assert need_practice(s) == 1
    s.retention_passed = True
    assert need_practice(s) == 0


def test_essential_learning_prohibits_substitution_in_learning_purpose():
    # Full substitution on all capabilities; learning outcome targets cap 0.
    action = AssistanceAction((1.0,) * K, (0.0,) * K, (0.0,) * K)
    s = InteractionState()  # not mastered, so NeedPractice = 1
    prohibited = action_prohibited(
        action, Purpose(1, 0, 0), outcome_idx=0,
        declared_learning_requirement=True,
        interaction=s, params=__import__("pdap").PredicateParams(),
    )
    assert prohibited


def test_essential_learning_allows_substitution_in_performance_purpose():
    action = AssistanceAction((1.0,) * K, (0.0,) * K, (0.0,) * K)
    s = InteractionState()
    prohibited = action_prohibited(
        action, Purpose(0, 1, 0), outcome_idx=0,
        declared_learning_requirement=False,
        interaction=s, params=__import__("pdap").PredicateParams(),
    )
    assert not prohibited
