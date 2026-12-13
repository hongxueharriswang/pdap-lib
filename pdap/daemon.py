"""Receding-horizon preservation daemon (Section 5.8, Appendix A.5)."""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from .dynamics import DynamicsParams, transition
from .statistics import critical_value, clopper_pearson_lower


@dataclass
class DaemonConfig:
    p_min: float = 0.90
    alpha_conf: float = 0.05
    delta: float = 0.02
    beta: float = 0.10
    local_horizon: int = 50
    extended_horizon: int = 500
    n_sim: int = None          # None => use power-calibrated value
    preserve_threshold: float = 0.6
    attainment_epsilon: float = 0.10


@dataclass
class CertificationResult:
    certified: bool
    reason: str
    estimated_prob: float = None
    lower_bound: float = None
    n_sim: int = None
    phase: str = ""


class PreservationDaemon:
    """Receding-horizon statistical preservation monitor."""

    def __init__(self, config: DaemonConfig, dynamics: DynamicsParams, rng):
        self.cfg = config
        self.dynamics = dynamics
        self.rng = rng
        if config.n_sim is not None:
            self._resolved_n_sim = int(config.n_sim)
        else:
            self._resolved_n_sim = self._resolve_n_sim()

    def _resolve_n_sim(self) -> int:
        from scipy.stats import binom
        p_min = self.cfg.p_min
        alpha = self.cfg.alpha_conf
        p_1 = min(p_min + self.cfg.delta, 1.0)
        target = 1.0 - self.cfg.beta
        for n in range(50, 20000):
            k_star = critical_value(n, p_min, alpha)
            if k_star is None:
                continue
            power = 1.0 - binom.cdf(k_star - 1, n, p_1)
            if power >= target:
                return n
        return self.cfg.n_sim or 1000

    @property
    def resolved_n_sim(self) -> int:
        return self._resolved_n_sim

    def certify(self, action, C, tau, mandatory_set, t, T, t_achieve,
                task_sampler, policy_rollout) -> CertificationResult:
        if not mandatory_set:
            return CertificationResult(True, "no mandatory capabilities",
                                       phase="trivial")
        # Development phase
        dev_results = []
        for j in mandatory_set:
            tj = t_achieve.get(j)
            if tj is None or t >= tj:
                continue
            if tj - t > self.cfg.extended_horizon:
                return CertificationResult(
                    False,
                    f"attainment horizon {tj - t} > H_ext "
                    f"({self.cfg.extended_horizon}); cannot certify",
                    phase="development",
                )
            count = 0
            for _ in range(self._resolved_n_sim):
                C_sim, tau_sim = C.copy(), tau.copy()
                for tt in range(t, tj):
                    q, e, _, _ = task_sampler(tt)
                    a_sim = action if tt == t else policy_rollout(C_sim, tt)
                    C_sim, tau_sim = transition(C_sim, tau_sim, q, e, a_sim,
                                                self.dynamics, self.rng)
                if C_sim[j] >= self.cfg.preserve_threshold:
                    count += 1
            lb = clopper_pearson_lower(count, self._resolved_n_sim,
                                       self.cfg.alpha_conf)
            dev_results.append((j, count / self._resolved_n_sim, lb))
        if dev_results:
            worst = min(dev_results, key=lambda r: r[2])
            certified = worst[2] >= 1.0 - self.cfg.attainment_epsilon
            return CertificationResult(
                certified, "development-phase attainment check",
                estimated_prob=worst[1], lower_bound=worst[2],
                n_sim=self._resolved_n_sim, phase="development",
            )
        # Preservation phase
        pres_results = []
        H_t = min(self.cfg.local_horizon, T - t)
        for j in mandatory_set:
            tj = t_achieve.get(j)
            if tj is None or t < tj:
                continue
            count = 0
            for _ in range(self._resolved_n_sim):
                C_sim, tau_sim = C.copy(), tau.copy()
                ok = True
                for tt in range(t, t + H_t):
                    q, e, _, _ = task_sampler(tt)
                    a_sim = action if tt == t else policy_rollout(C_sim, tt)
                    C_sim, tau_sim = transition(C_sim, tau_sim, q, e, a_sim,
                                                self.dynamics, self.rng)
                    if C_sim[j] < self.cfg.preserve_threshold:
                        ok = False
                        break
                if ok:
                    count += 1
            lb = clopper_pearson_lower(count, self._resolved_n_sim,
                                       self.cfg.alpha_conf)
            pres_results.append((j, count / self._resolved_n_sim, lb))
        if pres_results:
            worst = min(pres_results, key=lambda r: r[2])
            certified = worst[2] >= self.cfg.p_min
            return CertificationResult(
                certified, "preservation-phase local check",
                estimated_prob=worst[1], lower_bound=worst[2],
                n_sim=self._resolved_n_sim, phase="preservation",
            )
        return CertificationResult(True, "no active check", phase="none")
