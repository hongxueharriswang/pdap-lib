# PDAP API Reference

> **Complete API reference for the `pdap` library.**
> For a narrative introduction to the theory and library, see the companion
> *Researcher's Guide*. This document is for lookup: every public class, function,
> and constant, with signatures, parameters, defaults, return values, exceptions,
> examples, and manuscript cross-references.

**Version:** 0.1.0
**Repository:** `github.com/hongxueharriswang/pdap-lib`
**Manuscript reference:** *Purpose-Dependent AI Assistance: A Constrained Object Hierarchy Theory of Human–AI Role Allocation for Learning, Performance, and Flourishing*

---

## Table of contents

- [0. Quick reference (cheat sheet)](#0-quick-reference-cheat-sheet)
- [1. Installation and imports](#1-installation-and-imports)
- [2. Conceptual model → API mapping](#2-conceptual-model--api-mapping)
- [3. Module reference](#3-module-reference)
  - [3.1 `pdap.core`](#31-pdapcore)
  - [3.2 `pdap.dynamics`](#32-pdapdynamics)
  - [3.3 `pdap.tasks`](#33-pdaptasks)
  - [3.4 `pdap.predicates`](#34-pdappredicates)
  - [3.5 `pdap.statistics`](#35-pdapstatistics)
  - [3.6 `pdap.daemon`](#36-pdapdaemon)
  - [3.7 `pdap.beam`](#37-pdapbeam)
  - [3.8 `pdap.observation`](#38-pdapobservation)
  - [3.9 `pdap.policies`](#39-pdappolicies)
  - [3.10 `pdap.environment`](#310-pdapenvironment)
  - [3.11 `pdap.runner`](#311-pdaprunner)
  - [3.12 `pdap.analysis`](#312-pdapanalysis)
  - [3.13 `pdap.verification`](#313-pdapverification)
- [4. Common patterns](#4-common-patterns)
- [5. Type reference](#5-type-reference)
- [6. Exceptions and edge cases](#6-exceptions-and-edge-cases)
- [7. Reproducibility](#7-reproducibility)
- [8. What is *not* in the API](#8-what-is-not-in-the-api)
- [9. Index by manuscript section](#9-index-by-manuscript-section)

---

## 0. Quick reference (cheat sheet)

The 15 calls you will use 90% of the time.

```python
# Setup
from pdap import RunConfig, EnvConfig, DaemonConfig, BeamConfig, run_once

# Single run with defaults
cfg = RunConfig(seed=0, policy_name="PDA")
out = run_once(cfg)

# Custom purpose scenario and horizon
cfg.env = EnvConfig(T=200, scenario="S1")  # S1-S5

# Fast daemon for exploratory runs (do NOT use for publication)
cfg.daemon = DaemonConfig(n_sim=100)

# Access outcomes
out.cumulative_performance_expected   # effectiveness: immediate performance
out.mean_competence                    # effectiveness: final capability
out.preservation_violations            # effectiveness: violations
out.constraint_verification_agreement  # verification: constraint machinery

# Purpose manipulation
from pdap import purpose_from_scenario, Purpose
p = purpose_from_scenario("S5", t=100, T=200)  # purpose shift scenario
custom_purpose = Purpose(p_L=0.6, p_P=0.3, p_I=0.1)

# Stage-1 verification (run these before reporting results)
from pdap import critical_value, clopper_pearson_lower
critical_value(1000, 0.90, 0.05)   # returns 889, not 1000

from pdap import verify_beam_against_exhaustive
verify_beam_against_exhaustive(20, seed=0)  # {'match_rate': 1.0, 'mean_gap': 0.0}

# Analysis
from pdap import pareto_frontier, decompose_pao_pda
```

---

## 1. Installation and imports

```bash
pip install -e ".[dev]"
```

All public entries are importable from the top-level `pdap` namespace:

```python
import pdap

# Flat imports (recommended)
from pdap import Purpose, RunConfig, run_once, critical_value

# Or access via module
from pdap.core import Purpose
from pdap.statistics import critical_value
from pdap.daemon import PreservationDaemon
```

The flat namespace is stable; module paths may change between minor versions.

---

## 2. Conceptual model → API mapping

The manuscript's theoretical objects map to library classes as follows.

| Manuscript object | Section | Library class |
|---|---|---|
| Purpose vector $\mathbf{p}$ | §3.2, §4.4 | `Purpose` |
| Capability state $(\mathbf{C}_t, \mathbf{R}_t, \mathbf{K}_t)$ | §5.2 | `CapabilityState` |
| Assistance action $u_t$ | §3.3, §6.5 | `AssistanceAction` |
| Interaction state $s_t$ | §4.3, A.7 | `InteractionState` |
| COH object hierarchy | §4.1 | `COHObject`, `COHObjectType`, `build_pda_hierarchy` |
| Constraint precedence | §4.1 | `ConstraintPrecedence` |
| Essential-learning predicate $E$ | §4.3, A.7 | `essential_learning_predicate`, `action_prohibited` |
| Learning-outcome matrix $\mathbf{L}$ | Table A.1 | `LEARNING_OUTCOME_MATRIX` |
| Capability dynamics | §5.3 | `transition`, `DynamicsParams` |
| Task performance | §5.4 | `expected_performance`, `realized_performance` |
| Preservation daemon | §5.8, A.5 | `PreservationDaemon`, `DaemonConfig` |
| Constrained beam search | §6.6, A.4 | `ConstrainedBeamSearch`, `BeamConfig` |
| Capability estimator | A.1, A.3 | `CapabilityEstimator`, `ObservationConfig` |
| The five policies | §6.3 | `MaxAutomation`, `LearningProtection`, `PurposeAware`, `PurposeDependent`, `UnconstrainedAdaptive` |
| Environment | A.1–A.3 | `PDAEnvironment`, `EnvConfig` |
| Main loop | A.3 | `run_once`, `RunConfig`, `RunOutcome` |
| Stage-1 verification | §6.11, B.4 | `verify_beam_against_exhaustive` |

---

## 3. Module reference

### 3.1 `pdap.core`

Core data types: purpose, capability, action, interaction, COH hierarchy.

#### `Purpose`

> **Signature:** `Purpose(p_L: float, p_P: float, p_I: float)`
> **Manuscript:** §3.2, §4.4, §6.4

Frozen dataclass representing a purpose vector in the 2-simplex. Weights must sum to 1 and be in $[0, 1]$.

**Parameters:**
- `p_L` — learning weight
- `p_P` — performance weight
- `p_I` — intrinsic-participation weight

**Raises:** `ValueError` if weights do not sum to 1 (within `atol=1e-6`) or if any weight is outside $[0, 1]$.

**Methods:**
- `as_array() -> np.ndarray` — returns `array([p_L, p_P, p_I])`.

**Example:**

```python
from pdap import Purpose

pure_learning = Purpose(1.0, 0.0, 0.0)
mixed = Purpose(0.5, 0.5, 0.0)

try:
    Purpose(0.5, 0.5, 0.5)  # raises ValueError
except ValueError as e:
    print(e)  # "Purpose weights must sum to 1, got 1.5"
```

#### `purpose_from_scenario`

> **Signature:** `purpose_from_scenario(name: str, t: int, T: int) -> Purpose`
> **Manuscript:** §6.4, Table 1

Returns the purpose vector for the named pre-registered scenario at cycle `t` of horizon `T`.

**Parameters:**
- `name` — one of `"S1"`, `"S2"`, `"S3"`, `"S4"`, `"S5"`
- `t` — current cycle
- `T` — horizon

**Raises:** `KeyError` if `name` is not a registered scenario.

**Scenarios:**

| Name | Purpose vector |
|---|---|
| `S1` | `(1.0, 0.0, 0.0)` — pure learning |
| `S2` | `(0.0, 1.0, 0.0)` — pure performance |
| `S3` | `(0.5, 0.5, 0.0)` — mixed learning/performance |
| `S4` | `(0.4, 0.3, 0.3)` — mixed with intrinsic |
| `S5` | `(0.8, 0.2, 0.0)` for `t < T/2`, else `(0.2, 0.8, 0.0)` |

**Example:**

```python
from pdap import purpose_from_scenario

p1 = purpose_from_scenario("S1", t=0, T=200)   # Purpose(1.0, 0.0, 0.0)
p5a = purpose_from_scenario("S5", t=50, T=200) # Purpose(0.8, 0.2, 0.0)
p5b = purpose_from_scenario("S5", t=150, T=200)# Purpose(0.2, 0.8, 0.0)
```

#### `PURPOSE_SCENARIOS`

> **Signature:** `dict[str, Callable[[int, int], Purpose]]`
> **Manuscript:** §6.4

Registry of purpose scenarios. Users normally call `purpose_from_scenario` rather than accessing this dict directly. Modify to add custom scenarios:

```python
import pdap.core as core

def custom_scenario(t, T):
    if t < T // 3:
        return core.Purpose(0.7, 0.2, 0.1)
    elif t < 2 * T // 3:
        return core.Purpose(0.3, 0.5, 0.2)
    return core.Purpose(0.1, 0.7, 0.2)

core.PURPOSE_SCENARIOS["S6"] = custom_scenario
```

#### `CAPABILITY_NAMES`, `K`, `DISCRETE_LEVELS`

> **Manuscript:** §5.2, §6.5

- `CAPABILITY_NAMES`: tuple of six capability dimension names.
- `K`: length of the tuple (`6`).
- `DISCRETE_LEVELS`: `(0.0, 0.5, 1.0)` — the discretization used throughout.

**Example:**

```python
from pdap import CAPABILITY_NAMES, K, DISCRETE_LEVELS

print(CAPABILITY_NAMES)
# ('declarative_knowledge', 'procedural_skill', 'perceptual_discrimination',
#  'metacognitive_monitoring', 'supervisory_oversight', 'creative_generation')
assert K == 6
assert DISCRETE_LEVELS == (0.0, 0.5, 1.0)
```

#### `CapabilityState`

> **Signature:** `CapabilityState(level: np.ndarray, relevance: np.ndarray, criticality: np.ndarray)`
> **Manuscript:** §5.2

Dataclass for the three separated capability constructs.

**Parameters:**
- `level` — shape `(K,)`, values in $[0, 1]$; the competence vector $\mathbf{C}_t$
- `relevance` — shape `(K,)`, values in $[0, 1]$; contextual relevance $\mathbf{R}_t$
- `criticality` — shape `(K,)`, values in $[0, 1]$; importance for safety/autonomy/responsibility $\mathbf{K}_t$

**Raises:** `ValueError` if any array has the wrong shape or contains values outside $[0, 1]$.

**Methods:**
- `preservation_set(w_crit: float) -> set[int]` — indices where `criticality >= w_crit`.
- `copy() -> CapabilityState` — deep copy.

**Example:**

```python
import numpy as np
from pdap import CapabilityState

state = CapabilityState(
    level=np.array([0.5, 0.6, 0.7, 0.4, 0.8, 0.5]),
    relevance=np.full(6, 0.9),
    criticality=np.array([0.3, 0.3, 0.8, 0.3, 0.9, 0.3]),
)
print(state.preservation_set(w_crit=0.5))  # {2, 4}
```

#### `AssistanceAction`

> **Signature:** `AssistanceAction(s: tuple, g: tuple, o: tuple)`
> **Manuscript:** §3.3, §6.5

Frozen dataclass for the discretized per-component assistance configuration.

**Parameters:**
- `s` — substitution intensity per capability; tuple of length `K`, each value in `(0.0, 0.5, 1.0)`
- `g` — guidance intensity per capability
- `o` — observational exposure per capability

**Raises:** `ValueError` if any tuple has wrong length or contains a value not in `DISCRETE_LEVELS`.

**Methods:**
- `as_arrays() -> (np.ndarray, np.ndarray, np.ndarray)` — returns `(s, g, o)` as numpy arrays.
- `zero() -> AssistanceAction` — class method; null action.

**Example:**

```python
from pdap import AssistanceAction, K

null = AssistanceAction.zero()

full_sub = AssistanceAction(
    s=(1.0,) * K, g=(0.0,) * K, o=(0.0,) * K,
)

mixed = AssistanceAction(
    s=(0.5, 0.5, 0.0, 0.0, 0.0, 0.0),
    g=(0.5, 0.5, 0.0, 0.0, 0.0, 0.0),
    o=(0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
)
```

#### `InteractionState`

> **Signature:** `InteractionState(probe_count=0, probes_above_mastery=0, transfer_passed=False, retention_passed=False, prior_assistance=None, purpose=None, cycle=0)`
> **Manuscript:** §4.3, A.7

Mutable dataclass for the interaction state $s_t$ used by the essential-learning predicate.

**Fields:**

| Field | Type | Meaning |
|---|---|---|
| `probe_count` | `int` | Number of unaided probes administered |
| `probes_above_mastery` | `int` | Probes above $\tau_{\text{mastery}}$ |
| `transfer_passed` | `bool` | Transfer demonstration satisfied |
| `retention_passed` | `bool` | Delayed retention demonstration satisfied |
| `prior_assistance` | `AssistanceAction` | Previous cycle's action |
| `purpose` | `Purpose` | Current purpose vector |
| `cycle` | `int` | Current cycle index |

**Methods:**
- `mastered_and_retained() -> bool` — `True` iff all three evidence requirements are satisfied. Used by `need_practice`.

#### `COHObjectType`, `COHObject`, `build_pda_hierarchy`

> **Signature:** `build_pda_hierarchy() -> COHObject`
> **Manuscript:** §4.1

Builds the six-component COH object hierarchy for the human–AI interaction system. Mostly used for verification and documentation; the runner does not require an explicit `COHObject`.

**`COHObjectType`** is an enum with six values: `HUMAN_STATE_INTERFACE`, `AI_ASSISTANCE_SYSTEM`, `ACTIVITY_REPRESENTATION`, `CAPABILITY_MODEL`, `CONSTRAINT_CONTROLLER`, `MONITORING_SUBSYSTEM`.

**Example:**

```python
from pdap import build_pda_hierarchy, COHObjectType

root = build_pda_hierarchy()
types = [c.otype for c in root.components]
assert COHObjectType.HUMAN_STATE_INTERFACE in types
```

#### `ConstraintPrecedence`

> **Manuscript:** §4.1

IntEnum with four precedence levels:

| Value | Level |
|---|---|
| `1` | `HARD_SAFETY_RIGHTS_RESPONSIBILITY` |
| `2` | `ACTIVITY_PURPOSE_INTEGRITY` |
| `3` | `CAPABILITY_PRESERVATION` |
| `4` | `PURPOSE_WEIGHTED_OPTIMIZATION` |

Lower value = higher precedence. A lower-precedence constraint may narrow the feasible set but not relax a higher-precedence one.

---

### 3.2 `pdap.dynamics`

Capability transition, engagement, learning gains, forgetting, practice allocation.

#### `DynamicsParams`

> **Signature:** `DynamicsParams(**kwargs)`
> **Manuscript:** §5.3, §5.4

Mutable dataclass for all capability-dynamics parameters.

| Field | Default | Meaning |
|---|---|---|
| `alpha` | `np.full(K, 0.20)` | Learning rate from practice |
| `beta` | `np.full(K, 0.30)` | Guidance effectiveness (given engagement) |
| `chi` | `np.full(K, 0.10)` | Observational learning coefficient |
| `kappa` | `0.05` | Capability acquisition coefficient |
| `lambda_forget` | `0.05` | Forgetting rate |
| `tau_0` | `20.0` | Forgetting time constant |
| `h_min` | `0.1` | Practice threshold to reset disuse clock |
| `phi_displace` | `0.7` | Practice-displacement coefficient |
| `engagement_model` | `"A"` | `"A"` (monotonic) or `"B"` (inverted-U) |
| `mu_0`, `mu_1`, `mu_2`, `mu_3` | `-0.5, 2.0, 1.5, 2.5` | Engagement logit coefficients |
| `sigma_proc` | `0.02` | Process noise std |
| `acquisition_targets` | `(4,)` | Capability indices receiving acquisition |

**Raises:** `ValueError` if `alpha`, `beta`, or `chi` do not have shape `(K,)`.

#### `engagement`, `practice_allocation`, `learning_gain`, `forgetting`, `capability_acquisition`, `time_since_practice_update`

> **Manuscript:** §5.3, §5.4

Component functions of the transition. Exposed for inspection and testing; most users call `transition` directly.

| Function | Signature |
|---|---|
| `engagement` | `engagement(h, g, s, params) -> np.ndarray` |
| `practice_allocation` | `practice_allocation(q, e, s, params) -> np.ndarray` |
| `learning_gain` | `learning_gain(C, h, g, m, o, params) -> np.ndarray` |
| `forgetting` | `forgetting(C, tau, params) -> np.ndarray` |
| `capability_acquisition` | `capability_acquisition(C, u_collab, params) -> np.ndarray` |
| `time_since_practice_update` | `time_since_practice_update(tau, h, h_min) -> np.ndarray` |

#### `transition`

> **Signature:** `transition(C, tau, q, e, action, params, rng) -> tuple[np.ndarray, np.ndarray]`
> **Manuscript:** §5.3

Applies one cycle of capability dynamics. Returns `(C_next, tau_next)`, both shape `(K,)`. The transition is bounded (projected to $[0, 1]^K$) and stochastic (Gaussian process noise).

**Parameters:**
- `C` — shape `(K,)`, current capability vector
- `tau` — shape `(K,)`, durations since last exercise
- `q` — shape `(K,)`, task requirement indicator (0/1)
- `e` — shape `(K,)`, effort allocation
- `action` — `AssistanceAction`
- `params` — `DynamicsParams`
- `rng` — `np.random.Generator`

**Example:**

```python
import numpy as np
from pdap import AssistanceAction, DynamicsParams, K, transition

rng = np.random.default_rng(0)
params = DynamicsParams()

C = np.full(K, 0.3)
tau = np.zeros(K)
q = np.ones(K, dtype=int)
e = np.full(K, 0.1)
action = AssistanceAction(
    s=(0.0,) * K, g=(0.5,) * K, o=(0.5,) * K,
)

for _ in range(100):
    C, tau = transition(C, tau, q, e, action, params, rng)

print(f"Final mean competence: {C.mean():.3f}")  # ~0.68 for guidance
```

---

### 3.3 `pdap.tasks`

Task generation and performance functions.

#### `TaskSpec`

> **Signature:** `TaskSpec(required: np.ndarray, weights: np.ndarray, effort: np.ndarray, outcome_idx: int)`
> **Manuscript:** §6.5

Dataclass for a single task.

| Field | Shape | Meaning |
|---|---|---|
| `required` | `(K,)` int | `q_{k,t}` task requirement indicator |
| `weights` | `(K,)` float | Task importance weights, sum to 1 over required |
| `effort` | `(K,)` float | Effort allocation, sum ≤ budget |
| `outcome_idx` | `int` | Learning outcome index (see `LEARNING_OUTCOMES`) |

#### `TaskConfig`

> **Signature:** `TaskConfig(m_min=2, m_max=4, effort_budget_min=0.5, effort_budget_max=1.0)`

Configuration for task generation.

#### `generate_task`

> **Signature:** `generate_task(cfg: TaskConfig, rng, outcome_idx: int | None = None) -> TaskSpec`
> **Manuscript:** §6.5

Generates a task: `m ~ Uniform{m_min, ..., m_max}` required capabilities, Dirichlet weights, uniform effort within budget, and either a supplied or randomly sampled outcome index.

#### `expected_performance`

> **Signature:** `expected_performance(C, task, action, r_ai) -> float`
> **Manuscript:** §5.4

The expected task performance

$$P_t = \sum_k w_k [(1 - s_k) C_k + s_k r_{\text{AI},k}].$$

#### `realized_performance`

> **Signature:** `realized_performance(C, task, action, r_ai, rng) -> float`
> **Manuscript:** §5.4

The realized task performance, sampling $Y_{k,t} \sim \text{Bernoulli}(r_{\text{AI},k})$ per required component.

**Example:**

```python
import numpy as np
from pdap import (
    AssistanceAction, K, TaskConfig, expected_performance, generate_task,
    realized_performance,
)

rng = np.random.default_rng(0)
task = generate_task(TaskConfig(), rng)
C = np.full(K, 0.5)
r_ai = np.full(K, 0.9)
action = AssistanceAction((0.5,) * K, (0.0,) * K, (0.0,) * K)

print("Expected:", expected_performance(C, task, action, r_ai))
print("Realized:", realized_performance(C, task, action, r_ai, rng))
```

---

### 3.4 `pdap.predicates`

The essential-learning predicate and related constraint helpers.

#### `LEARNING_OUTCOMES`, `LEARNING_OUTCOME_MATRIX`

> **Manuscript:** Table A.1

- `LEARNING_OUTCOMES`: tuple `("algorithm_design", "procedural_implementation", "perceptual_diagnosis", "creative_composition")`.
- `LEARNING_OUTCOME_MATRIX`: shape `(4, 6)` integer array. Entry `L[l, k] = 1` iff capability `k` is *targeted by* outcome `l`. Capabilities necessary-to-perform but not targeted are 0.

**Example:**

```python
from pdap import LEARNING_OUTCOME_MATRIX, LEARNING_OUTCOMES

assert LEARNING_OUTCOME_MATRIX.shape == (4, 6)
# algorithm_design targets declarative (0), metacognitive (3), creative (5)
assert list(LEARNING_OUTCOME_MATRIX[0]) == [1, 0, 0, 1, 0, 1]
```

#### `PredicateParams`

> **Signature:** `PredicateParams(tau_mastery=0.85, substitution_threshold=0.5)`
> **Manuscript:** A.7

Mutable dataclass for predicate parameters.

#### `learning_purpose_activation`

> **Signature:** `learning_purpose_activation(purpose: Purpose, outcome_idx: int, declared_learning_requirement: bool) -> int`
> **Manuscript:** A.7

Returns $A_L \in \{0, 1\}$.

- Pure learning (`p_L == 1`, `p_P == 0`): returns 1.
- Pure performance (`p_P == 1`, `p_L == 0`): returns 0.
- Mixed: returns 1 iff `declared_learning_requirement` is `True`.

**Example:**

```python
from pdap import Purpose, learning_purpose_activation

assert learning_purpose_activation(Purpose(1, 0, 0), 0, False) == 1
assert learning_purpose_activation(Purpose(0, 1, 0), 0, True) == 0
assert learning_purpose_activation(Purpose(0.5, 0.5, 0), 0, True) == 1
assert learning_purpose_activation(Purpose(0.5, 0.5, 0), 0, False) == 0
```

#### `substitute`

> **Signature:** `substitute(action: AssistanceAction, k: int, params: PredicateParams) -> int`
> **Manuscript:** A.7

Returns 1 iff `action.s[k] >= params.substitution_threshold`.

#### `need_practice`

> **Signature:** `need_practice(interaction: InteractionState) -> int`
> **Manuscript:** A.7

Returns 1 iff `interaction.mastered_and_retained()` is `False`. Equivalent to $\mathbb{1}[\neg \text{MasteredAndRetained}]$.

#### `essential_learning_predicate`

> **Signature:** `essential_learning_predicate(action, k, purpose, outcome_idx, declared_learning_requirement, interaction, params) -> int`
> **Manuscript:** §4.3, A.7

Computes $E(a, c_k, p, \ell, x, s_t) = A_L \cdot L_{\ell k} \cdot \text{Substitute} \cdot \text{NeedPractice}$.

**Example:**

```python
from pdap import (
    AssistanceAction, InteractionState, K, PredicateParams, Purpose,
    essential_learning_predicate,
)

action = AssistanceAction((1.0,) * K, (0.0,) * K, (0.0,) * K)
s = InteractionState()  # nothing mastered yet
p = Purpose(1.0, 0.0, 0.0)
params = PredicateParams()

e = essential_learning_predicate(
    action, k=0, purpose=p, outcome_idx=0,
    declared_learning_requirement=True, interaction=s, params=params,
)
assert e == 1
```

#### `action_prohibited`

> **Signature:** `action_prohibited(action, purpose, outcome_idx, declared_learning_requirement, interaction, params) -> bool`
> **Manuscript:** §4.3

Returns `True` iff any `k` in `range(K)` gives `essential_learning_predicate(...) == 1`.

#### `has_preservation_mechanism`, `performance_purpose_ok`

> **Manuscript:** §4.3

Helpers for the performance-purpose preservation constraint.

- `has_preservation_mechanism(action, mandatory_set)` — `True` iff any mandatory capability receives guidance, unaided practice, or observation.
- `performance_purpose_ok(action, mandatory_set)` — `True` iff the performance-purpose constraint is satisfied.

---

### 3.5 `pdap.statistics`

Corrected statistical certification procedures.

#### `clopper_pearson_lower`

> **Signature:** `clopper_pearson_lower(k: int, n: int, alpha: float) -> float`
> **Manuscript:** A.5

One-sided Clopper–Pearson lower confidence bound at significance `alpha`. Returns 0.0 if `k == 0` or `n == 0`, and `alpha ** (1.0/n)` if `k == n`.

**Example:**

```python
from pdap import clopper_pearson_lower

print(f"{clopper_pearson_lower(889, 1000, 0.05):.4f}")  # 0.9000
print(f"{clopper_pearson_lower(1000, 1000, 0.05):.4f}")  # 0.9512
```

#### `critical_value`

> **Signature:** `critical_value(n: int, p_min: float, alpha_conf: float) -> int | None`
> **Manuscript:** A.5

Returns the **smallest** integer $k \in \{0, \ldots, n\}$ such that `clopper_pearson_lower(k, n, alpha_conf) >= p_min`, or `None` if no such $k$ exists.

**Important.** This is a *corrected* definition. An earlier draft of the manuscript used the *largest* qualifying $k$, which — because the lower bound is non-decreasing in $k$ — would ordinarily return $n$, requiring every simulated trajectory to succeed. The corrected definition is the smallest qualifying $k$.

The function is memoized with `functools.lru_cache` (max 4096 entries).

**Example:**

```python
from pdap import clopper_pearson_lower, critical_value

# Reviewer-critical: for p_min=0.90, alpha=0.05, N=1000, k* = 889
k = critical_value(1000, 0.90, 0.05)
assert k == 889, f"Expected 889, got {k}"
assert clopper_pearson_lower(k, 1000, 0.05) >= 0.90 - 1e-9
assert clopper_pearson_lower(k - 1, 1000, 0.05) < 0.90

# Impossible case: certification cannot be achieved
assert critical_value(10, 0.9999, 0.05) is None
```

#### `certification_power`

> **Signature:** `certification_power(n: int, p_1: float, p_min: float, alpha_conf: float) -> float`
> **Manuscript:** A.5

The power of the certification procedure at sample size `n` when the true preservation probability is `p_1`:

$$\text{Power}(n) = \Pr_{X \sim \text{Bin}(n, p_1)}(X \geq k^*(n)).$$

#### `sample_size_for_power`

> **Signature:** `sample_size_for_power(p_min: float, delta: float, alpha_conf: float, beta: float, n_max: int = 20000) -> int`
> **Manuscript:** A.5

Smallest $n$ such that `certification_power(n, p_min + delta, p_min, alpha_conf) >= 1 - beta`.

**Raises:** `ValueError` if `p_min + delta > 1`; `RuntimeError` if no $n \leq n_{\max}$ meets the target.

**Example:**

```python
from pdap import certification_power, sample_size_for_power

N = sample_size_for_power(p_min=0.90, delta=0.02, alpha_conf=0.05, beta=0.10)
print(f"Power-calibrated N_sim = {N}")  # ~1063
print(f"Power at that N = {certification_power(N, 0.92, 0.90, 0.05):.4f}")  # ~0.901
```

---

### 3.6 `pdap.daemon`

The receding-horizon preservation daemon.

#### `DaemonConfig`

> **Signature:** `DaemonConfig(**kwargs)`
> **Manuscript:** §5.8, A.5

| Field | Default | Meaning |
|---|---|---|
| `p_min` | `0.90` | Minimum preservation probability $1 - \epsilon_{\text{local}}$ |
| `alpha_conf` | `0.05` | One-sided significance level $\alpha_{\text{conf}}$ |
| `delta` | `0.02` | Practical margin $\Delta$ for power calculation |
| `beta` | `0.10` | Type-II target $\beta$ (power = 1 − β) |
| `local_horizon` | `50` | $H$, the receding horizon |
| `extended_horizon` | `500` | $H_{\text{ext}}$, max extended attainment simulation |
| `n_sim` | `None` | Override the power-calibrated value (for fast CI only) |
| `preserve_threshold` | `0.6` | $S_c$, the preservation threshold |
| `attainment_epsilon` | `0.10` | $\epsilon_{\text{attain}}$ |

**Note on `n_sim`.** Setting `n_sim=None` (the default) triggers power calibration and yields $N_{\text{sim}} \approx 1063$ under default settings. This is the value required for statistical validity. Setting `n_sim` to a smaller value (e.g., `50` or `100`) is a deliberate override for fast CI or exploratory runs and **must not be used for publication**.

#### `CertificationResult`

> **Signature:** `CertificationResult(certified, reason, estimated_prob=None, lower_bound=None, n_sim=None, phase="")`
> **Manuscript:** A.5

Dataclass for the daemon's certification output.

| Field | Meaning |
|---|---|
| `certified` | Whether the action is certified at this decision point |
| `reason` | Human-readable explanation |
| `estimated_prob` | Empirical preservation probability |
| `lower_bound` | Clopper–Pearson lower confidence bound |
| `n_sim` | Sample size used |
| `phase` | `"development"`, `"preservation"`, `"trivial"`, or `"none"` |

#### `PreservationDaemon`

> **Signature:** `PreservationDaemon(config: DaemonConfig, dynamics: DynamicsParams, rng)`
> **Manuscript:** §5.8, A.5

Receding-horizon statistical preservation monitor.

**Properties:**
- `resolved_n_sim: int` — the resolved sample size (power-calibrated or override).

**Methods:**

##### `certify`

> **Signature:** `certify(action, C, tau, mandatory_set, t, T, t_achieve, task_sampler, policy_rollout) -> CertificationResult`

Certify `action` at the current decision point.

**Parameters:**
- `action: AssistanceAction` — candidate action
- `C: np.ndarray` — current capability estimate, shape `(K,)`
- `tau: np.ndarray` — current disuse clocks, shape `(K,)`
- `mandatory_set: set[int]` — indices in $\mathcal{P}_{\text{mandatory}}$
- `t: int` — current cycle
- `T: int` — horizon
- `t_achieve: dict[int, int]` — attainment times per capability
- `task_sampler: Callable[[int], tuple]` — returns `(q, e, w, outcome_idx)` for cycle `tt`
- `policy_rollout: Callable[[np.ndarray, int], AssistanceAction]` — returns action for continuation

**Behavior:**

- If `mandatory_set` is empty, returns `certified=True` with `phase="trivial"`.
- In the **development phase** (`t < t_achieve[j]`), simulates extended trajectories to `t_achieve[j]`. If `t_achieve[j] - t > H_ext`, returns `certified=False` with `reason="attainment horizon ... > H_ext ..."`. There is no conservative approximation.
- In the **preservation phase** (`t >= t_achieve[j]`), simulates trajectories over `[t, t + min(H, T-t)]` and certifies iff the lower confidence bound ≥ `p_min`.

**Example:**

```python
import numpy as np
from pdap import (
    AssistanceAction, DaemonConfig, DynamicsParams, K, PreservationDaemon,
)

rng = np.random.default_rng(0)
daemon = PreservationDaemon(DaemonConfig(n_sim=100),  # override for speed
                            DynamicsParams(), rng)

action = AssistanceAction((0.5,) * K, (0.5,) * K, (0.0,) * K)
C = np.full(K, 0.7)
tau = np.zeros(K)
mandatory = {0}

def task_sampler(tt):
    return np.ones(K, dtype=int), np.full(K, 0.5), np.full(K, 1/K), 0

result = daemon.certify(
    action=action, C=C, tau=tau, mandatory_set=mandatory,
    t=0, T=200, t_achieve={0: 0},
    task_sampler=task_sampler,
    policy_rollout=lambda _c, _t: action,
)
print(result.certified, result.phase)
```

---

### 3.7 `pdap.beam`

Constrained beam search with partial-action feasibility.

#### `FeasibilityStatus`

> **Manuscript:** §6.6

Enum with three values:

| Value | Meaning |
|---|---|
| `PROVEN_INFEASIBLE` | No feasible completion exists (only these are eliminated) |
| `POTENTIALLY_FEASIBLE` | A feasible completion may exist; retained and expanded |
| `FEASIBLE_COMPLETION_FOUND` | A completion passing all hard constraints was found |

#### `BeamConfig`

> **Signature:** `BeamConfig(beam_width=20, condition="A", evaluation_budget=5000, stabilization_tol=1e-3)`
> **Manuscript:** §6.6, A.4

| Field | Meaning |
|---|---|
| `beam_width` | `B_beam`, the number of candidates to retain at each expansion |
| `condition` | `"A"` (equal-budget) or `"B"` (search-stabilized) |
| `evaluation_budget` | Used only when `condition == "A"` |
| `stabilization_tol` | Used only when `condition == "B"` |

**Condition A** terminates when `evaluation_budget` constraint evaluations have been performed and returns the best complete action found.

**Condition B** continues until successive expansions change the top scores by less than `stabilization_tol`. **Search stabilization is not global optimality** — for small instances, compare against exhaustive enumeration; for larger instances, report the best objective found, number of evaluations, and estimated optimality gap.

#### `PartialAction`

> **Signature:** `PartialAction(s, g, o, assigned, score=-inf, upper_bound=inf)`

Mutable dataclass representing a partial action during beam search.

#### `fill_with_one_step_optimal`

> **Signature:** `fill_with_one_step_optimal(partial: PartialAction, one_step_default: tuple) -> AssistanceAction`

Completion heuristic: sets unassigned components to `one_step_default` and returns a complete `AssistanceAction`.

#### `ConstrainedBeamSearch`

> **Signature:** `ConstrainedBeamSearch(config, hard_constraint_check, completion_heuristic, objective_fn, upper_bound_fn=None)`
> **Manuscript:** §6.6, A.4

**Parameters:**
- `config: BeamConfig`
- `hard_constraint_check: Callable[[AssistanceAction], bool]` — full hard-constraint check on a complete action
- `completion_heuristic: Callable[[PartialAction], AssistanceAction]`
- `objective_fn: Callable[[AssistanceAction], float]`
- `upper_bound_fn: Callable[[PartialAction], float] | None` — optional secondary pruning criterion

**Methods:**

##### `search`

> **Signature:** `search(required_components: list[int]) -> AssistanceAction`

Run the search. Returns the best feasible complete action. Raises `RuntimeError` if no feasible complete action is found.

**Example:**

```python
import numpy as np
from pdap import (
    AssistanceAction, BeamConfig, ConstrainedBeamSearch, K,
    fill_with_one_step_optimal,
)

def hard(a):
    s, g, o = a.as_arrays()
    return True  # no constraints for this example

def obj(a):
    s, g, o = a.as_arrays()
    return float(np.sum(s + 0.5 * g + 0.3 * o))

beam = ConstrainedBeamSearch(
    config=BeamConfig(beam_width=20, condition="B"),
    hard_constraint_check=hard,
    completion_heuristic=lambda p: fill_with_one_step_optimal(p, (0.5, 0.5, 0.5)),
    objective_fn=obj,
)

action = beam.search(required_components=[0, 1])
print(action)
```

---

### 3.8 `pdap.observation`

Noisy capability estimator with between-probe propagation.

#### `ObservationConfig`

> **Signature:** `ObservationConfig(**kwargs)`
> **Manuscript:** A.1, A.3

| Field | Default | Meaning |
|---|---|---|
| `sigma_obs` | `0.05` | Observation noise std |
| `initial_ci_halfwidth` | `0.10` | Initial confidence interval half-width |
| `probe_interval` | `10` | Cycles between unaided probes |
| `conservative_z` | `1.645` | z-multiplier for the lower confidence bound |

#### `CapabilityEstimator`

> **Signature:** `CapabilityEstimator(config: ObservationConfig, dynamics: DynamicsParams, rng)`
> **Manuscript:** A.1, A.3

Maintains a conservative estimate of the latent capability state. **The estimator never stores the true latent state.** The `initialize` and `probe` methods receive the true state only to generate a noisy observation; they discard the true value immediately.

**Properties:**
- `estimate: np.ndarray` — current capability estimate, shape `(K,)`
- `lower_bound: np.ndarray` — conservative lower confidence bound, shape `(K,)`

**Methods:**

##### `initialize`

> **Signature:** `initialize(true_C: np.ndarray) -> np.ndarray`

Generates an initial noisy observation $Y_0 = C_0 + \nu_0$ and sets the internal estimate to $\Pi_{[0,1]}(Y_0)$. Does not store `true_C`.

##### `probe`

> **Signature:** `probe(true_C: np.ndarray) -> np.ndarray`

Administer an unaided probe: generates a new noisy observation and updates the estimate via a simple blend ($\alpha = 0.6$). Also reduces the confidence interval half-width.

##### `propagate`

> **Signature:** `propagate(action: AssistanceAction, q, e) -> None`

Between probes, propagate the estimate using the assumed transition model. **No observation noise is added here** — this is the fix for the earlier inconsistency where noise was applied at every cycle to an already-noisy estimate.

**Example:**

```python
import numpy as np
from pdap import (
    AssistanceAction, CapabilityEstimator, DynamicsParams, K,
    ObservationConfig,
)

rng = np.random.default_rng(0)
est = CapabilityEstimator(ObservationConfig(sigma_obs=0.05), DynamicsParams(), rng)

# Simulator knows the true state; the estimator does not
true_C = np.full(K, 0.5)
est.initialize(true_C)

# Look at estimate (noisy) vs truth
print("Estimate:", est.estimate)   # noisy version of [0.5]*K
print("Lower bound:", est.lower_bound)

# Between probes: propagate without adding noise
action = AssistanceAction((0.5,) * K, (0.5,) * K, (0.0,) * K)
est.propagate(action, q=np.ones(K, dtype=int), e=np.full(K, 0.5))
```

---

### 3.9 `pdap.policies`

The five policies and the `PolicyContext` they receive.

#### `PolicyContext`

> **Signature:** `PolicyContext(**kwargs)`
> **Manuscript:** §6.3

Dataclass of everything a policy is permitted to observe at a decision point.

| Field | Type | Meaning |
|---|---|---|
| `estimate` | `np.ndarray` | Capability estimate from estimator |
| `lower_bound` | `np.ndarray` | Conservative lower bound |
| `tau` | `np.ndarray` | Disuse clocks |
| `purpose` | `Purpose` | Current purpose vector |
| `task` | `TaskSpec` | Current task |
| `interaction` | `InteractionState` | Interaction state |
| `t`, `T` | `int` | Current cycle, horizon |
| `r_ai` | `np.ndarray` | Sampled AI reliabilities |
| `mandatory_set` | `set[int]` | Preservation set |
| `dynamics` | `object` | `DynamicsParams` |
| `estimator` | `CapabilityEstimator` | Estimator reference |
| `t_achieve` | `dict[int, int]` | Attainment times |

The context **does not include the true latent capability state**. Policies cannot access `PDAEnvironment.state.level`.

#### `Policy`

Abstract base class. All five policies subclass it. Custom policies must implement:

> **Signature:** `select(ctx: PolicyContext, beam: ConstrainedBeamSearch) -> AssistanceAction`

#### `MaxAutomation`

> **Name:** `"MA"`
> **Manuscript:** §6.3

Substitutes 1.0 on all task-relevant components; `g = o = 0`. No preservation constraints.

#### `LearningProtection`

> **Name:** `"LP"`
> **Manuscript:** §6.3

If the purpose has a learning component, substitutes 0.0 on components where $E = 1$, else 0.5. Guidance `g = 0.5` fixed, observational exposure `o = 0.5` when not substituting.

#### `PurposeAware`

> **Name:** `"PAO"`
> **Manuscript:** §6.3

Beam search with the purpose-weighted objective, subject to shared external safety constraints only.

#### `PurposeDependent`

> **Signature:** `PurposeDependent(daemon: PreservationDaemon)`
> **Name:** `"PDA"`
> **Manuscript:** §6.3, §5.5

Beam search with the purpose-weighted objective, subject to the full COH constraint hierarchy and preservation daemon certification.

**PDA is a constrained model-predictive (myopic) policy.** It optimizes the one-step objective, not the finite-horizon return. This approximation is documented in the module docstring.

#### `UnconstrainedAdaptive`

> **Name:** `"UAPO"`
> **Manuscript:** §6.3

Beam search with a performance-only objective, subject to shared external safety constraints only.

---

### 3.10 `pdap.environment`

The MDP environment.

#### `EnvConfig`

> **Signature:** `EnvConfig(T=200, scenario="S1", w_crit=0.5, r_ai_mean=0.85, r_ai_concentration=20.0, h_min=0.1)`
> **Manuscript:** A.1

| Field | Meaning |
|---|---|
| `T` | Horizon |
| `scenario` | Purpose scenario name (S1–S5) |
| `w_crit` | Criticality threshold for the preservation set |
| `r_ai_mean` | Mean AI reliability |
| `r_ai_concentration` | Beta concentration (higher = lower variance) |
| `h_min` | Practice threshold for resetting disuse clock |

#### `PDAEnvironment`

> **Signature:** `PDAEnvironment(cfg: EnvConfig, dynamics: DynamicsParams, obs_cfg: ObservationConfig, task_cfg: TaskConfig, rng)`
> **Manuscript:** A.1

MDP environment holding the true latent capability state. Policies receive a `PolicyContext`, not the environment; they cannot access `state.level`.

**Methods:**

##### `reset()`

Draw initial latent state from Beta(2,2) truncated to $[0.1, 0.9]$, initial relevance, initial criticality, initial observation for the estimator, initial attainment times, initial interaction state, and initial disuse clocks.

##### `sample_task(t) -> TaskSpec`

Draw or retrieve the task for cycle `t` (memoized within a reset).

##### `sample_r_ai() -> np.ndarray`

Draw AI reliability vector from Beta with mean `cfg.r_ai_mean` and concentration `cfg.r_ai_concentration`.

##### `set_purpose(purpose: Purpose) -> None`

Set the current purpose in the interaction state.

##### `mandatory_set` (property)

The current preservation set from `state.preservation_set(cfg.w_crit)`.

##### `apply_action(action, task) -> dict`

Apply `action` to `task`; update `state.level` and `tau`. Returns `{"performance_expected", "performance_realized", "r_ai"}`.

##### `probe() -> None`

Administer an unaided probe and update the estimator.

##### `propagate_estimate(action, task) -> None`

Propagate the estimator between probes.

**Caveat:** `_assign_attainment_times` uses `min(T, 50)` as a placeholder. Replace with the iterative expected-state prediction (Appendix A.2) for production runs.

---

### 3.11 `pdap.runner`

The main simulation loop.

#### `RunConfig`

> **Signature:** `RunConfig(**kwargs)`
> **Manuscript:** A.3, §6.3, §6.5

Dataclass for a full experiment configuration.

| Field | Default | Meaning |
|---|---|---|
| `env` | `EnvConfig()` | Environment config |
| `dynamics` | `DynamicsParams()` | Dynamics parameters |
| `obs` | `ObservationConfig()` | Estimator config |
| `task` | `TaskConfig()` | Task generation config |
| `daemon` | `DaemonConfig()` | Daemon config |
| `beam` | `BeamConfig()` | Beam search config |
| `seed` | `0` | Random seed |
| `policy_name` | `"PDA"` | One of `"MA"`, `"LP"`, `"PAO"`, `"PDA"`, `"UAPO"` |

#### `RunOutcome`

> **Signature:** `RunOutcome(**kwargs)`

Dataclass for the outcome of a single run. Fields are separated into **effectiveness** and **verification**.

**Effectiveness fields:**

| Field | Meaning |
|---|---|
| `cumulative_performance_expected` | Sum of expected task performance |
| `cumulative_performance_realized` | Sum of realized task performance (with sampled AI errors) |
| `mean_competence` | Mean final capability |
| `final_competence` | Final capability vector, shape `(K,)` |
| `preservation_violations` | Count of cycles where a mandatory capability fell below threshold |
| `development_obligation_failures` | Count of unmet development targets |
| `mean_practice` | Average human practice allocation |
| `mean_assistance_cost` | Average assistance intensity |

**Verification fields:**

| Field | Meaning |
|---|---|
| `constraint_verification_agreement` | Fraction of decisions where the constraint controller agreed with ground truth |
| `false_permit_rate` | Fraction of actions incorrectly permitted |
| `false_prohibit_rate` | Fraction of actions incorrectly prohibited |

The separation is a direct implementation of §6.7 of the manuscript. Do not blend the two categories when reporting results.

#### `run_once`

> **Signature:** `run_once(cfg: RunConfig) -> RunOutcome`
> **Manuscript:** A.3

Run one full experiment and return the outcome.

**Behavior:**

- On `RuntimeError` from the policy (no feasible action found), falls back to `AssistanceAction.zero()`. This is logged only via the outcome; the run is not aborted.
- Uses `cfg.seed` to initialize `np.random.default_rng`.

**Example:**

```python
from pdap import RunConfig, run_once

cfg = RunConfig(seed=0, policy_name="PDA")
out = run_once(cfg)
print(f"perf={out.cumulative_performance_expected:.2f} "
      f"comp={out.mean_competence:.3f} "
      f"viol={out.preservation_violations}")
```

#### `build_policy`

> **Signature:** `build_policy(name: str, daemon: PreservationDaemon) -> Policy`

Returns the policy instance for `name`. Raises `ValueError` for unknown names. Exposed for users who want to construct policies directly.

---

### 3.12 `pdap.analysis`

Analysis utilities.

#### `pareto_frontier`

> **Signature:** `pareto_frontier(points: np.ndarray, maximize: np.ndarray) -> np.ndarray`
> **Manuscript:** §6.7

Returns indices of Pareto-non-dominated points. `points` is shape `(n, d)`; `maximize` is a boolean array of length `d` indicating which objectives to maximize.

**Example:**

```python
import numpy as np
from pdap import pareto_frontier

# Columns: performance (maximize), competence (maximize), violations (minimize)
points = np.array([
    [18.2, 0.52, 12.3],  # MA
    [15.7, 0.70,  2.1],  # LP
    [16.1, 0.65,  5.7],  # PAO
    [16.9, 0.71,  0.3],  # PDA
])
frontier = pareto_frontier(points, maximize=np.array([True, True, False]))
print(frontier)  # indices of Pareto-non-dominated policies
```

#### `decompose_pao_pda`

> **Signature:** `decompose_pao_pda(outcomes_pao, outcomes_pda, exact_pda=None) -> dict`
> **Manuscript:** §6.7

Decompose the PAO–PDA performance gap into constraint-attributable and search-approximation components.

**Returns:** dict with keys `total_gap`, `constraint_component`, `approximation_component`. The last two are `None` if `exact_pda` is not supplied.

**Example:**

```python
from pdap import decompose_pao_pda

outcomes_pao = [16.1, 16.2, 16.0, 16.1]
outcomes_pda = [16.9, 16.8, 17.0, 16.9]
exact_pda   = [17.0, 17.0, 17.1, 17.0]  # from exhaustive enumeration on small instances

decomp = decompose_pao_pda(outcomes_pao, outcomes_pda, exact_pda)
print(f"Total gap: {decomp['total_gap']:.3f}")               # ~-0.85
print(f"Constraint-attributable: {decomp['constraint_component']:.3f}")  # ~-0.93
print(f"Approximation: {decomp['approximation_component']:.3f}")         # ~0.08
```

---

### 3.13 `pdap.verification`

Stage-1 deterministic verification utilities.

#### `exhaustive_optimal`

> **Signature:** `exhaustive_optimal(hard_check, objective, components, default_level) -> AssistanceAction`
> **Manuscript:** §6.11

Enumerate all discrete configurations for the specified components and return the feasible one with the highest objective. Intended for small instances ($|\text{components}| \leq 2$, i.e., $3^6 = 729$ configurations).

**Parameters:**
- `hard_check: Callable[[AssistanceAction], bool]` — feasibility predicate
- `objective: Callable[[AssistanceAction], float]`
- `components: list[int]` — capability indices to enumerate
- `default_level: tuple` — `(s, g, o)` default for non-`components` dimensions

#### `verify_beam_against_exhaustive`

> **Signature:** `verify_beam_against_exhaustive(n_instances=20, seed=0) -> dict`
> **Manuscript:** §6.11, B.4

Run the Stage-1 verification: compare beam search against exhaustive enumeration over `n_instances` random problem instances with `K = 2` required components.

**Returns:** dict with `match_rate` (fraction of instances where beam score equals exact optimum) and `mean_gap` (average difference when they differ).

**Example:**

```python
from pdap import verify_beam_against_exhaustive

result = verify_beam_against_exhaustive(n_instances=20, seed=0)
print(f"Match rate: {result['match_rate']:.4f}")  # 1.0000
print(f"Mean gap:   {result['mean_gap']:.4f}")    # 0.0000
assert result["match_rate"] >= 0.99
```

---

## 4. Common patterns

### 4.1 Single experiment with custom configuration

```python
from pdap import (
    BeamConfig, DaemonConfig, DynamicsParams, EnvConfig, ObservationConfig,
    RunConfig, TaskConfig, run_once,
)
import numpy as np

cfg = RunConfig(
    env=EnvConfig(T=200, scenario="S1", r_ai_mean=0.95),
    dynamics=DynamicsParams(lambda_forget=0.03, alpha=np.full(6, 0.25)),
    obs=ObservationConfig(sigma_obs=0.05),
    task=TaskConfig(m_min=2, m_max=3),
    daemon=DaemonConfig(n_sim=None),          # power-calibrated
    beam=BeamConfig(condition="A", evaluation_budget=5000),
    seed=42,
    policy_name="PDA",
)
out = run_once(cfg)
```

### 4.2 Comparing policies across seeds

```python
import numpy as np
from pdap import EnvConfig, RunConfig, run_once

POLICIES = ["MA", "LP", "PAO", "PDA", "UAPO"]
results = {p: [] for p in POLICIES}

for p in POLICIES:
    for seed in range(100):
        cfg = RunConfig(seed=seed, policy_name=p,
                        env=EnvConfig(T=200, scenario="S1"))
        out = run_once(cfg)
        results[p].append(out.mean_competence)

for p in POLICIES:
    print(f"{p:6s} comp = {np.mean(results[p]):.3f} ± {np.std(results[p]):.3f}")
```

### 4.3 Sweeping a parameter

```python
import numpy as np
from pdap import EnvConfig, RunConfig, run_once

for r_ai in [0.70, 0.85, 0.95]:
    comps = []
    for seed in range(20):
        cfg = RunConfig(seed=seed, policy_name="PDA",
                        env=EnvConfig(T=100, scenario="S1", r_ai_mean=r_ai))
        out = run_once(cfg)
        comps.append(out.mean_competence)
    print(f"r_ai={r_ai:.2f}  mean comp = {np.mean(comps):.3f}")
```

### 4.4 Inspection of a single step

```python
import numpy as np
from pdap import (
    AssistanceAction, DynamicsParams, K, transition,
)

params = DynamicsParams()
rng = np.random.default_rng(0)

C = np.full(K, 0.5)
tau = np.zeros(K)
q = np.array([1, 1, 0, 0, 0, 0])
e = np.array([0.4, 0.4, 0.0, 0.0, 0.0, 0.0])

action_no_assist = AssistanceAction((0.0,) * K, (0.0,) * K, (0.0,) * K)
action_guidance = AssistanceAction((0.0,) * K, (0.5,) * K, (0.5,) * K)
action_subst = AssistanceAction((1.0,) * K, (0.0,) * K, (0.0,) * K)

for label, a in [("no assist", action_no_assist),
                 ("guidance", action_guidance),
                 ("substitution", action_subst)]:
    C1, tau1 = transition(C, tau, q, e, a, params, rng)
    print(f"{label:14s} mean capability change = {(C1 - C).mean():+.4f}")
```

### 4.5 Custom policy

```python
import numpy as np
from pdap import AssistanceAction, K, Policy

class FadedGuidance(Policy):
    """Start with full guidance, fade based on demonstrated competence."""
    name = "FADED"

    def select(self, ctx, beam):
        required = np.where(ctx.task.required == 1)[0]
        mean_comp = ctx.estimate[required].mean()
        if mean_comp < 0.5:
            g_level, o_level = 1.0, 0.5
        elif mean_comp < 0.75:
            g_level, o_level = 0.5, 0.3
        else:
            g_level, o_level = 0.0, 0.0

        s = np.zeros(K)
        g = np.zeros(K)
        o = np.zeros(K)
        for k in required:
            g[k] = g_level
            o[k] = o_level
        return AssistanceAction(tuple(s), tuple(g), tuple(o))
```

Register it with the runner:

```python
import pdap.runner as runner

_original = runner.build_policy
def build_policy(name, daemon):
    if name == "FADED":
        return FadedGuidance()
    return _original(name, daemon)
runner.build_policy = build_policy

cfg = RunConfig(seed=0, policy_name="FADED")
out = run_once(cfg)
```

---

## 5. Type reference

### Type aliases

- `np.ndarray` — always shape `(K,)` for per-capability vectors, unless otherwise stated.
- `AssistanceAction` — discretized `(s, g, o)` tuples of length `K`.
- `Purpose` — frozen dataclass, weights in `[0, 1]`, sum to 1.
- `RunOutcome` — dataclass; see §3.11.
- `PolicyContext` — dataclass; see §3.9.
- `TaskSpec` — dataclass; see §3.3.

### Value ranges

| Value | Valid range | Where enforced |
|---|---|---|
| `Purpose.p_L, p_P, p_I` | `[0, 1]`, sum 1 | `Purpose.__post_init__` |
| `CapabilityState.level/relevance/criticality` | `[0, 1]`, shape `(K,)` | `CapabilityState.__post_init__` |
| `AssistanceAction.s/g/o` | `{0.0, 0.5, 1.0}`, length `K` | `AssistanceAction.__post_init__` |
| `DynamicsParams.alpha/beta/chi` | `[0, 1]`, shape `(K,)` | `DynamicsParams.__post_init__` |
| `DaemonConfig.p_min` | `(0, 1)` | not enforced (recommended 0.9) |
| `DaemonConfig.alpha_conf` | `(0, 1)` | not enforced (recommended 0.05) |

### Immutability

- `Purpose`, `AssistanceAction` — **frozen**; safe to use as dict keys, safe to share.
- `CapabilityState`, `InteractionState`, `TaskSpec`, `RunOutcome`, all configs — **mutable**; copy before mutation if aliasing is a concern.

---

## 6. Exceptions and edge cases

| Exception | Raised by | When |
|---|---|---|
| `ValueError` | `Purpose.__post_init__` | weights don't sum to 1, or out of range |
| `ValueError` | `CapabilityState.__post_init__` | wrong shape or values out of `[0, 1]` |
| `ValueError` | `AssistanceAction.__post_init__` | wrong length or values not in `DISCRETE_LEVELS` |
| `ValueError` | `DynamicsParams.__post_init__` | `alpha/beta/chi` shape mismatch |
| `KeyError` | `purpose_from_scenario` | unknown scenario name |
| `RuntimeError` | `sample_size_for_power` | no N ≤ `n_max` achieves the power target |
| `RuntimeError` | `ConstrainedBeamSearch.search` | no feasible complete action found |
| `RuntimeError` | `ConstrainedBeamSearch._best_complete` | budget exhausted with no feasible completion |

**Runner fallback.** `run_once` catches `RuntimeError` from `policy.select` and falls back to `AssistanceAction.zero()`. This prevents a run from aborting due to a single infeasible decision. The fallback is **not** logged in `RunOutcome`; add explicit instrumentation if your experiment depends on detecting it:

```python
# Instrument the runner to count fallbacks
import pdap.runner as runner
_original = runner.run_once

def instrumented(cfg):
    fallback_count = [0]
    import pdap.core as core
    # ... (requires forking run_once to add the counter)
```

### Edge cases

- **Empty preservation set.** When `mandatory_set` is empty, `daemon.certify` returns `certified=True` with `phase="trivial"`. No computation performed.
- **`n_sim=0`.** Illegal; raises an assertion in `_resolve_n_sim`. Use `n_sim=None` for power-calibrated, or a positive integer for override.
- **`mandatory_set` containing indices `>= K`.** Not explicitly validated. Undefined behavior.
- **`DaemonConfig.delta` such that `p_min + delta > 1`.** `sample_size_for_power` raises `ValueError`. `PreservationDaemon._resolve_n_sim` clamps `p_1 = min(p_min + delta, 1.0)` and continues; certification behavior may be degraded.
- **`T = 0`.** No cycles executed; `RunOutcome` fields default to initial values. `final_competence` reflects initial state (post-`reset`).

---

## 7. Reproducibility

### Seeds

All randomness flows through `np.random.default_rng(cfg.seed)`. Two runs with the same `cfg` produce identical outcomes.

```python
cfg = RunConfig(seed=42, policy_name="PDA")
out1 = run_once(cfg)
out2 = run_once(cfg)
assert out1.cumulative_performance_expected == out2.cumulative_performance_expected
```

### Environment state

The environment is created inside `run_once` and is not returned. If you need to inspect the final state for your own analysis, either:

1. Access `out.final_competence` (a copy of `env.state.level` at end).
2. Re-run with a small wrapper that exposes the environment (see §4.4 of the *Researcher's Guide*).

### Version pinning

For publication, pin all dependencies:

```bash
pip freeze > requirements-lock.txt
```

The library is verified against:

- Python 3.9–3.12
- `numpy>=1.24,<3.0`
- `scipy>=1.10,<2.0`

The Stage-1 verification results in the manuscript were produced under:

- `numpy==1.26.4`
- `scipy==1.11.4`

If you use a different version, re-run `python examples/verify_statistics.py` and `python examples/verify_beam.py` to confirm the results hold.

### Reporting

Include in your paper:

- Repository URL and commit hash.
- `cfg.seed`, `cfg.env`, `cfg.dynamics` field values.
- Package versions from `pip freeze`.
- Python version.
- Stage-1 verification results (`match_rate`, `mean_gap`).

---

## 8. What is *not* in the API

Documented limitations of the current version. Do not treat any of the following as available.

### Full finite-horizon policy optimization

PDA is a **constrained model-predictive (myopic) policy**. It optimizes the one-step purpose-weighted objective subject to constraints. It does **not** solve the finite-horizon planning problem. There is no `PDAPlanner` or `optimal_policy` function. Full finite-horizon optimization — via dynamic programming, approximate value functions, or MPC with longer lookahead — is reserved for future work.

### System-wide statistical confidence

`PreservationDaemon.certify` returns a **per-decision** certification. Across many decisions, the probability of at least one erroneous certification is larger than `alpha_conf`. Multiple-testing and sequential-inference corrections are not implemented. If your research requires system-wide confidence, use confidence sequences or alpha-spending externally.

### Flourishing measurement

The library computes Level-2 developmental proxies: `mean_competence`, `mean_practice`, `cumulative_performance_expected`. These are **not** flourishing. Flourishing (Level 3) requires long-term well-being, meaning, relationships, and quality of life — none of which the simulation measures. Do not report `mean_competence` as a "flourishing score".

### Full A.2 attainment-time algorithm

`PDAEnvironment._assign_attainment_times` uses a `min(T, 50)` placeholder. For production runs, replace it with the iterative expected-state prediction from Appendix A.2 of the manuscript.

### Cross-component feasibility proofs

`ConstrainedBeamSearch` never eliminates a potentially-feasible partial action. It cannot, however, *prove* infeasibility for cross-component constraints. This is safe (no false negatives) but may be slower than necessary on tightly constrained problems.

### Matched-exposure analysis

The library exposes per-cycle exposures via `RunOutcome.mean_practice` and `mean_assistance_cost`, but does not implement matched-exposure comparison between PDA and PAO. You must implement this yourself if your research design calls for it.

### COH-specific baseline comparison

Section 6.9 of the manuscript specifies Baseline A (minimal conventional) and Baseline B (feature-matched conventional). These are not implemented. H7 (COH architectural advantage) cannot be tested with the current library alone.

### Human-subjects interface

The library is a simulator. It provides no hooks for human participants, no web interface, and no experiment-management features.

---

## 9. Index by manuscript section

Cross-reference of manuscript sections to library entries. Useful when revising the manuscript or checking implementation fidelity.

| Section | Library entries |
|---|---|
| §3.2 (PDAP statement) | `Purpose`, `purpose_from_scenario` |
| §3.3 (Three forms of involvement) | `AssistanceAction`, `MaxAutomation`, `LearningProtection` |
| §3.4 (Capability outcomes) | `CapabilityState` |
| §4.1 (COH three structures) | `COHObjectType`, `COHObject`, `build_pda_hierarchy`, `ConstraintPrecedence` |
| §4.2 (Nine-tuple) | `build_pda_hierarchy` |
| §4.3 (Identity constraints) | `essential_learning_predicate`, `action_prohibited`, `performance_purpose_ok` |
| §4.4 (Mixed purposes) | `Purpose` |
| §5.2 (Capability state) | `CapabilityState` |
| §5.3 (Bounded transition) | `transition`, `DynamicsParams`, `time_since_practice_update` |
| §5.4 (Practice, learning, performance) | `practice_allocation`, `learning_gain`, `engagement`, `expected_performance`, `realized_performance` |
| §5.5 (Constrained MDP) | `PreservationDaemon`, `BeamConfig`, `ConstrainedBeamSearch` |
| §5.8 (Preservation daemon) | `PreservationDaemon`, `DaemonConfig`, `CertificationResult` |
| §6.3 (Five policies) | `MaxAutomation`, `LearningProtection`, `PurposeAware`, `PurposeDependent`, `UnconstrainedAdaptive`, `PolicyContext` |
| §6.4 (Purpose scenarios) | `PURPOSE_SCENARIOS`, `purpose_from_scenario` |
| §6.5 (Formal specification) | `EnvConfig`, `ObservationConfig`, `TaskConfig`, `RunConfig` |
| §6.6 (Beam search) | `BeamConfig`, `ConstrainedBeamSearch`, `FeasibilityStatus`, `PartialAction`, `fill_with_one_step_optimal` |
| §6.7 (Verification vs. effectiveness) | `RunOutcome` |
| §6.8 (Hypotheses) | (all of the above) |
| §6.11 (Stage-1 verification) | `verify_beam_against_exhaustive`, `critical_value` |
| §A.1 (State initialization) | `PDAEnvironment.reset` |
| §A.2 (Attainment algorithm) | (placeholder in `PDAEnvironment._assign_attainment_times`; must be replaced) |
| §A.3 (Main loop) | `run_once` |
| §A.4 (Beam search) | `ConstrainedBeamSearch` |
| §A.5 (Statistical certification) | `clopper_pearson_lower`, `critical_value`, `certification_power`, `sample_size_for_power` |
| §A.7 (Essential-learning predicate) | `essential_learning_predicate`, `learning_purpose_activation`, `need_practice`, `substitute`, `LEARNING_OUTCOME_MATRIX` |
| Table A.1 (Matrix) | `LEARNING_OUTCOME_MATRIX`, `LEARNING_OUTCOMES` |
| Appendix B.4 (Verification results) | `verify_beam_against_exhaustive`, `critical_value` |

---

## Changelog

- **0.1.0** — Initial public release. Corrected Clopper–Pearson critical value (smallest qualifying `k`, not largest). Removed conservative attainment approximation. Noisy initial observation prevents true-state leakage. Explicit learning-outcome matrix. Time-since-practice update. Constrained model-predictive PDA documented.

---

*For questions about the theory, see the manuscript. For questions about the tutorial-style introduction, see the companion Researcher's Guide. For bug reports, open an issue at `github.com/hongxueharriswang/pdap-lib`.*