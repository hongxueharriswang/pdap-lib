"""Capability dynamics (Section 5.3-5.4)."""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from .core import K, AssistanceAction


@dataclass
class DynamicsParams:
    alpha: np.ndarray = None
    beta: np.ndarray = None
    chi: np.ndarray = None
    kappa: float = 0.05
    lambda_forget: float = 0.05
    tau_0: float = 20.0
    h_min: float = 0.1
    phi_displace: float = 0.7
    engagement_model: str = "A"
    mu_0: float = -0.5
    mu_1: float = 2.0
    mu_2: float = 1.5
    mu_3: float = 2.5
    sigma_proc: float = 0.02
    acquisition_targets: tuple = (4,)

    def __post_init__(self):
        if self.alpha is None:
            self.alpha = np.full(K, 0.20)
        if self.beta is None:
            self.beta = np.full(K, 0.30)
        if self.chi is None:
            self.chi = np.full(K, 0.10)
        for name in ("alpha", "beta", "chi"):
            if getattr(self, name).shape != (K,):
                raise ValueError(f"{name} must have shape ({K},)")


def sigmoid(x):
    return 1.0 / (1.0 + np.exp(-x))


def engagement(h, g, s, params: DynamicsParams):
    if params.engagement_model == "A":
        z = params.mu_0 + params.mu_1 * h + params.mu_2 * g - params.mu_3 * s
    elif params.engagement_model == "B":
        z = params.mu_0 + params.mu_1 * h + params.mu_2 * g * (1 - g) - params.mu_3 * s
    else:
        raise ValueError(f"Unknown engagement model {params.engagement_model!r}")
    return 1.0 / (1.0 + np.exp(-z))


def practice_allocation(q, e, s, params: DynamicsParams):
    return q * e * (1.0 - params.phi_displace * s)


def learning_gain(C, h, g, m, o, params: DynamicsParams):
    return (1.0 - C) * (params.alpha * h + params.beta * g * m + params.chi * o)


def forgetting(C, tau, params: DynamicsParams):
    return params.lambda_forget * C * (1.0 - np.exp(-tau / params.tau_0))


def capability_acquisition(C, u_collab, params: DynamicsParams):
    out = np.zeros(K)
    for k in params.acquisition_targets:
        out[k] = params.kappa * u_collab[k] * (1.0 - C[k])
    return out


def time_since_practice_update(tau, h, h_min):
    return np.where(h >= h_min, 0.0, tau + 1.0)


def transition(C, tau, q, e, action: AssistanceAction, params: DynamicsParams, rng):
    s, g, o = action.as_arrays()
    h = practice_allocation(q, e, s, params)
    m = engagement(h, g, s, params)
    G = learning_gain(C, h, g, m, o, params)
    D = forgetting(C, tau, params)
    u_collab = np.where(np.isin(np.arange(K), list(params.acquisition_targets)), s, 0.0)
    T = capability_acquisition(C, u_collab, params)
    eps = rng.normal(0.0, params.sigma_proc, size=K)
    C_next = np.clip(C + G - D + T + eps, 0.0, 1.0)
    tau_next = time_since_practice_update(tau, h, params.h_min)
    return C_next, tau_next
