"""Core types for the PDAP framework."""
from __future__ import annotations

import enum
from dataclasses import dataclass, field
from typing import Literal

import numpy as np

PurposeName = Literal["learning", "performance", "intrinsic", "mixed"]
CAPABILITY_NAMES = (
    "declarative_knowledge", "procedural_skill", "perceptual_discrimination",
    "metacognitive_monitoring", "supervisory_oversight", "creative_generation",
)
K = len(CAPABILITY_NAMES)
DISCRETE_LEVELS = (0.0, 0.5, 1.0)


@dataclass(frozen=True)
class Purpose:
    """A purpose vector (p_L, p_P, p_I) summing to 1."""
    p_L: float
    p_P: float
    p_I: float

    def __post_init__(self):
        s = self.p_L + self.p_P + self.p_I
        if not np.isclose(s, 1.0, atol=1e-6):
            raise ValueError(f"Purpose weights must sum to 1, got {s}")
        for name, v in (("p_L", self.p_L), ("p_P", self.p_P), ("p_I", self.p_I)):
            if v < 0 or v > 1:
                raise ValueError(f"{name} must be in [0,1], got {v}")

    def as_array(self) -> np.ndarray:
        return np.array([self.p_L, self.p_P, self.p_I])


PURPOSE_SCENARIOS = {
    "S1": lambda t, T: Purpose(1.0, 0.0, 0.0),
    "S2": lambda t, T: Purpose(0.0, 1.0, 0.0),
    "S3": lambda t, T: Purpose(0.5, 0.5, 0.0),
    "S4": lambda t, T: Purpose(0.4, 0.3, 0.3),
    "S5": lambda t, T: Purpose(0.8, 0.2, 0.0) if t < T // 2 else Purpose(0.2, 0.8, 0.0),
}


def purpose_from_scenario(name: str, t: int, T: int) -> Purpose:
    if name not in PURPOSE_SCENARIOS:
        raise KeyError(f"Unknown scenario {name!r}; available: {list(PURPOSE_SCENARIOS)}")
    return PURPOSE_SCENARIOS[name](t, T)


@dataclass
class CapabilityState:
    level: np.ndarray
    relevance: np.ndarray
    criticality: np.ndarray

    def __post_init__(self):
        for name, arr in (("level", self.level), ("relevance", self.relevance),
                          ("criticality", self.criticality)):
            if arr.shape != (K,):
                raise ValueError(f"{name} must have shape ({K},), got {arr.shape}")
            if np.any(arr < 0) or np.any(arr > 1):
                raise ValueError(f"{name} must be in [0,1]")

    def preservation_set(self, w_crit: float) -> set:
        return {int(k) for k in np.where(self.criticality >= w_crit)[0]}

    def copy(self) -> "CapabilityState":
        return CapabilityState(self.level.copy(), self.relevance.copy(),
                               self.criticality.copy())


class COHObjectType(enum.Enum):
    HUMAN_STATE_INTERFACE = "human_state_interface"
    AI_ASSISTANCE_SYSTEM = "ai_assistance_system"
    ACTIVITY_REPRESENTATION = "activity_representation"
    CAPABILITY_MODEL = "capability_model"
    CONSTRAINT_CONTROLLER = "constraint_controller"
    MONITORING_SUBSYSTEM = "monitoring_subsystem"


@dataclass
class COHObject:
    otype: COHObjectType
    components: list = field(default_factory=list)
    attributes: dict = field(default_factory=dict)
    identity_constraints: list = field(default_factory=list)
    trigger_constraints: list = field(default_factory=list)
    goal_constraints: list = field(default_factory=list)
    daemons: list = field(default_factory=list)


def build_pda_hierarchy() -> COHObject:
    return COHObject(
        otype=COHObjectType.AI_ASSISTANCE_SYSTEM,
        components=[
            COHObject(COHObjectType.HUMAN_STATE_INTERFACE),
            COHObject(COHObjectType.AI_ASSISTANCE_SYSTEM),
            COHObject(COHObjectType.ACTIVITY_REPRESENTATION),
            COHObject(COHObjectType.CAPABILITY_MODEL),
            COHObject(COHObjectType.CONSTRAINT_CONTROLLER),
            COHObject(COHObjectType.MONITORING_SUBSYSTEM),
        ],
    )


class ConstraintPrecedence(enum.IntEnum):
    HARD_SAFETY_RIGHTS_RESPONSIBILITY = 1
    ACTIVITY_PURPOSE_INTEGRITY = 2
    CAPABILITY_PRESERVATION = 3
    PURPOSE_WEIGHTED_OPTIMIZATION = 4


@dataclass(frozen=True)
class AssistanceAction:
    s: tuple
    g: tuple
    o: tuple

    def __post_init__(self):
        for name, arr in (("s", self.s), ("g", self.g), ("o", self.o)):
            if len(arr) != K:
                raise ValueError(f"{name} must have length {K}")
            for v in arr:
                if v not in DISCRETE_LEVELS:
                    raise ValueError(f"{name} value {v} not in {DISCRETE_LEVELS}")

    def as_arrays(self):
        return np.array(self.s), np.array(self.g), np.array(self.o)

    @classmethod
    def zero(cls) -> "AssistanceAction":
        return cls((0.0,) * K, (0.0,) * K, (0.0,) * K)


@dataclass
class InteractionState:
    probe_count: int = 0
    probes_above_mastery: int = 0
    transfer_passed: bool = False
    retention_passed: bool = False
    prior_assistance: AssistanceAction = field(default_factory=AssistanceAction.zero)
    purpose: Purpose = field(default_factory=lambda: Purpose(1.0, 0.0, 0.0))
    cycle: int = 0

    def mastered_and_retained(self) -> bool:
        return (self.probes_above_mastery >= 2
                and self.transfer_passed
                and self.retention_passed)
