"""Noisy capability estimator (Appendix A.1, A.3).

The estimator never stores the true latent capability. It receives a noisy
observation at probe time and propagates an internal estimate between probes.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from .core import K, AssistanceAction
from .dynamics import (DynamicsParams, engagement, learning_gain,
                       practice_allocation)


@dataclass
class ObservationConfig:
    sigma_obs: float = 0.05
    initial_ci_halfwidth: float = 0.10
    probe_interval: int = 10
    conservative_z: float = 1.645


class CapabilityEstimator:
    def __init__(self, config: ObservationConfig, dynamics: DynamicsParams, rng):
        self.cfg = config
        self.dynamics = dynamics
        self.rng = rng
        self._estimate = None
        self._ci_halfwidth = None

    def initialize(self, true_C: np.ndarray) -> np.ndarray:
        # Use true_C ONLY to generate a noisy observation; do not store it.
        obs = true_C + self.rng.normal(0.0, self.cfg.sigma_obs, size=K)
        self._estimate = np.clip(obs, 0.0, 1.0)
        self._ci_halfwidth = np.full(K, self.cfg.initial_ci_halfwidth)
        return self._estimate.copy()

    @property
    def estimate(self) -> np.ndarray:
        if self._estimate is None:
            raise RuntimeError("Estimator not initialized")
        return self._estimate.copy()

    @property
    def lower_bound(self) -> np.ndarray:
        return np.clip(self._estimate - self.cfg.conservative_z * self._ci_halfwidth,
                       0.0, 1.0)

    def probe(self, true_C: np.ndarray) -> np.ndarray:
        obs = true_C + self.rng.normal(0.0, self.cfg.sigma_obs, size=K)
        alpha = 0.6
        self._estimate = np.clip(alpha * obs + (1 - alpha) * self._estimate,
                                 0.0, 1.0)
        self._ci_halfwidth = np.maximum(self._ci_halfwidth * 0.7,
                                        self.cfg.sigma_obs * 0.5)
        return self._estimate.copy()

    def propagate(self, action: AssistanceAction, q, e) -> None:
        s, g, o = action.as_arrays()
        h = q * e * (1.0 - self.dynamics.phi_displace * s)
        m = engagement(h, g, s, self.dynamics)
        G = learning_gain(self._estimate, h, g, m, o, self.dynamics)
        D = (self.dynamics.lambda_forget * self._estimate
             * (1.0 - np.exp(-1.0 / self.dynamics.tau_0)))
        self._estimate = np.clip(self._estimate + G - D, 0.0, 1.0)
        self._ci_halfwidth = np.minimum(self._ci_halfwidth * 1.05, 0.25)
