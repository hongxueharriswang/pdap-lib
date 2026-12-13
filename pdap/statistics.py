"""Corrected statistical certification procedures (Appendix A.5).

The critical value is the *smallest* integer whose Clopper–Pearson lower bound
meets the threshold. Using the largest qualifying k (as in an earlier draft)
would ordinarily return N and require every simulated trajectory to succeed.
"""
from __future__ import annotations

from functools import lru_cache

import numpy as np
from scipy import stats


def clopper_pearson_lower(k: int, n: int, alpha: float) -> float:
    if n == 0:
        return 0.0
    if k == 0:
        return 0.0
    if k == n:
        return alpha ** (1.0 / n)
    return float(stats.beta.ppf(alpha, k, n - k + 1))


@lru_cache(maxsize=4096)
def critical_value(n: int, p_min: float, alpha_conf: float):
    """Smallest k in {0,...,n} with lower_bound(k, n, alpha_conf) >= p_min."""
    if n <= 0:
        return None
    if clopper_pearson_lower(n, n, alpha_conf) < p_min:
        return None
    lo, hi = 0, n
    while lo < hi:
        mid = (lo + hi) // 2
        if clopper_pearson_lower(mid, n, alpha_conf) >= p_min:
            hi = mid
        else:
            lo = mid + 1
    return lo


def certification_power(n: int, p_1: float, p_min: float,
                        alpha_conf: float) -> float:
    k_star = critical_value(n, p_min, alpha_conf)
    if k_star is None:
        return 0.0
    return float(1.0 - stats.binom.cdf(k_star - 1, n, p_1))


def sample_size_for_power(p_min: float, delta: float, alpha_conf: float,
                          beta: float, n_max: int = 20000) -> int:
    p_1 = p_min + delta
    if p_1 > 1.0:
        raise ValueError(f"p_min + delta = {p_1} exceeds 1; reduce delta")
    for n in range(10, n_max):
        if certification_power(n, p_1, p_min, alpha_conf) >= 1.0 - beta:
            return n
    raise RuntimeError(f"No sample size <= {n_max} achieves the power target")
