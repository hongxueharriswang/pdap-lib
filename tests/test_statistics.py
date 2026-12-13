"""Tests for the corrected statistical certification procedure."""
from pdap import (certification_power, clopper_pearson_lower, critical_value,
                  sample_size_for_power)


def test_critical_value_is_smallest_qualifying_k():
    n, p_min, alpha = 1000, 0.90, 0.05
    k = critical_value(n, p_min, alpha)
    assert k is not None
    assert k < n, "Critical value must be strictly less than N"
    assert clopper_pearson_lower(k, n, alpha) >= p_min - 1e-9
    if k > 0:
        assert clopper_pearson_lower(k - 1, n, alpha) < p_min


def test_critical_value_at_1000_is_889():
    """Reviewer-critical: for N=1000, p_min=0.90, alpha=0.05, k* = 889."""
    assert critical_value(1000, 0.90, 0.05) == 889


def test_critical_value_none_when_impossible():
    # p_min close to 1, small n: lower bound at n cannot reach p_min
    assert critical_value(10, 0.9999, 0.05) is None


def test_sample_size_exceeds_threshold():
    n = sample_size_for_power(p_min=0.90, delta=0.02, alpha_conf=0.05, beta=0.10)
    assert n > 1000
    power = certification_power(n, 0.92, 0.90, 0.05)
    assert power >= 0.89
