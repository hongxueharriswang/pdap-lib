"""pdap: Purpose-Dependent AI Assistance research library."""
from .core import (
    CAPABILITY_NAMES, DISCRETE_LEVELS, K, AssistanceAction, CapabilityState,
    ConstraintPrecedence, COHObjectType, InteractionState, PURPOSE_SCENARIOS,
    Purpose, build_pda_hierarchy, purpose_from_scenario,
)
from .dynamics import (
    DynamicsParams, engagement, forgetting, learning_gain,
    practice_allocation, time_since_practice_update, transition,
)
from .predicates import (
    LEARNING_OUTCOME_MATRIX, LEARNING_OUTCOMES, PredicateParams,
    action_prohibited, essential_learning_predicate,
    learning_purpose_activation, need_practice, performance_purpose_ok,
    substitute,
)
from .statistics import (
    certification_power, clopper_pearson_lower, critical_value,
    sample_size_for_power,
)
from .daemon import CertificationResult, DaemonConfig, PreservationDaemon
from .beam import (
    BeamConfig, ConstrainedBeamSearch, FeasibilityStatus, PartialAction,
    fill_with_one_step_optimal,
)
from .observation import CapabilityEstimator, ObservationConfig
from .policies import (
    LearningProtection, MaxAutomation, Policy, PolicyContext, PurposeAware,
    PurposeDependent, UnconstrainedAdaptive,
)
from .environment import EnvConfig, PDAEnvironment
from .runner import RunConfig, RunOutcome, run_once
from .analysis import decompose_pao_pda, pareto_frontier
from .verification import exhaustive_optimal, verify_beam_against_exhaustive

__all__ = [
    "CAPABILITY_NAMES", "DISCRETE_LEVELS", "K", "AssistanceAction",
    "CapabilityState", "ConstraintPrecedence", "COHObjectType",
    "InteractionState", "PURPOSE_SCENARIOS", "Purpose", "build_pda_hierarchy",
    "purpose_from_scenario",
    "DynamicsParams", "engagement", "forgetting", "learning_gain",
    "practice_allocation", "time_since_practice_update", "transition",
    "LEARNING_OUTCOME_MATRIX", "LEARNING_OUTCOMES", "PredicateParams",
    "action_prohibited", "essential_learning_predicate",
    "learning_purpose_activation", "need_practice", "performance_purpose_ok",
    "substitute",
    "certification_power", "clopper_pearson_lower", "critical_value",
    "sample_size_for_power",
    "CertificationResult", "DaemonConfig", "PreservationDaemon",
    "BeamConfig", "ConstrainedBeamSearch", "FeasibilityStatus",
    "PartialAction", "fill_with_one_step_optimal",
    "CapabilityEstimator", "ObservationConfig",
    "LearningProtection", "MaxAutomation", "Policy", "PolicyContext",
    "PurposeAware", "PurposeDependent", "UnconstrainedAdaptive",
    "EnvConfig", "PDAEnvironment",
    "RunConfig", "RunOutcome", "run_once",
    "decompose_pao_pda", "pareto_frontier",
    "exhaustive_optimal", "verify_beam_against_exhaustive",
]
