# pdap — Purpose-Dependent AI Assistance

> A Python reference implementation of the **Purpose-Dependent Assistance Principle (PDAP)**
> and its Constrained Object Hierarchy (COH) architecture, for researchers studying
> human–AI role allocation across learning, performance, and flourishing.

[![Python](https://img.shields.io/badge/python-3.9%2B-blue.svg)](#requirements)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](#license)
[![Status: Stage-1 verified](https://img.shields.io/badge/status-stage--1%20verified-yellow.svg)](#project-status)

---

## Table of contents

1. [What this library is](#what-this-library-is)
2. [The central claim](#the-central-claim)
3. [Project status](#project-status)
4. [Requirements](#requirements)
5. [Installation](#installation)
6. [Quick start](#quick-start)
7. [The five assistance policies](#the-five-assistance-policies)
8. [Architecture: what is inside](#architecture-what-is-inside)
9. [The essential-learning predicate](#the-essential-learning-predicate)
10. [The corrected Clopper–Pearson procedure](#the-corrected-clopperpearson-procedure)
11. [Running the Stage-1 verification](#running-the-stage-1-verification)
12. [Running experiments](#running-experiments)
13. [VS Code development](#vs-code-development)
14. [Common tasks](#common-tasks)
15. [What is *not* implemented](#what-is-not-implemented)
16. [How this library addresses reviewer concerns](#how-this-library-addresses-reviewer-concerns)
17. [Citation](#citation)
18. [License](#license)
19. [Contributing](#contributing)
20. [Contact](#contact)

---

## What this library is

`pdap` is a Python 3.9+ reference implementation of the computational theory in:

> **Purpose-Dependent AI Assistance: A Constrained Object Hierarchy Theory of
> Human–AI Role Allocation for Learning, Performance, and Flourishing**

The theory addresses a structural problem in applied AI: **the same AI action can have
opposite valence depending on why the human is engaged in the activity**. Task substitution
may be appropriate when the purpose is efficient performance, inappropriate when the
purpose is learning, and inappropriate for a third reason when the activity is valued as an
end in itself.

This library makes that theory **executable**. It provides:

- Purpose vectors and pre-registered scenarios (S1–S5).
- A capability dynamics model with learning gains, practice displacement, forgetting, and
  capability acquisition.
- An essential-learning predicate that activates by purpose, with an explicit
  learning-outcome matrix.
- A constrained beam search with partial-action feasibility.
- Five assistance policies (MA, LP, PAO, PDA, UAPO) that can be compared under shared
  information, computational budgets, and external safety constraints.
- A receding-horizon preservation daemon with a statistically justified certification
  procedure.
- A noisy capability estimator that structurally prevents true-state leakage.
- Stage-1 verification utilities that confirm the statistical and search machinery operate
  as intended on small-instance regimes where exact ground truth is available.

## The central claim

> **Purpose-Dependent Assistance Principle (PDAP).** The appropriate nature, scope, and
> degree of AI assistance in any human activity should be determined by the purposes of that
> activity, with priority given to human capability development when learning is intended,
> effective and responsible execution when performance is intended, and meaningful human
> participation when the activity itself contributes intrinsically to human flourishing.

The library operationalizes the logical structure of the framework:

```
Human Purpose
   → COH Constraint Evaluation
   → Permissible Assistance Set
   → Constrained Policy Selection
   → Human Activity and Capability Transitions
   → Long-Term Flourishing Evaluation
```

## Project status

| Stage | Description | Status |
|---|---|---|
| **1. Deterministic verification** | Constraint logic tested on small hand-constructed examples; beam search verified against exhaustive enumeration on `K ≤ 3`; corrected Clopper–Pearson procedure verified | **Completed** |
| **2. Small stochastic simulation** | `K=3`, `T=50`, reduced beam width | Pending |
| **3. Full simulation** | `K=6`, `T ∈ {50, 200, 1000}`, full beam width and sensitivity range | Pending |
| **4. Certification experiments** | End-to-end daemon certification rates under the power-calibrated `N_sim` procedure | Partially completed (procedure verified; end-to-end rates pending) |

The Stage-1 results are reported in **Section 6.11 and Appendix B.4** of the manuscript.
Stages 2–4 are specified in **Section 6.10 and Appendix A.9** and are the subject of a
companion computational study.

**This means the library is a working, verifiable artifact, but its substantive empirical
claims (hypotheses H1–H7 in Section 6.8) are not yet evaluated at scale.** Do not cite it
as if they were.

## Requirements

- **Python** 3.9 or later
- **pip** and **python3-venv**
  - Ubuntu/Debian: `sudo apt install python3-venv python3-pip`
  - Fedora: `sudo dnf install python3-pip`
  - Arch: `sudo pacman -S python python-pip`
- **git** (optional, for version control)

Runtime dependencies: `numpy>=1.24,<3.0`, `scipy>=1.10,<2.0`.
Development dependencies: `pytest>=7.0,<9.0`, `ruff>=0.1.0`.

## Installation

### Standard install (editable, with dev dependencies)

```bash
git clone https://github.com/hongxueharriswang/pdap-lib.git
cd pdap-lib
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -e ".[dev]"
```

### Using `requirements.txt`

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install -e .
```

### Bootstrap from scratch (no existing source)

If you don't have the repo yet, use the self-contained `bootstrap_pdap.py` script; it embeds
the entire library and sets up the project tree, virtual environment, VS Code configuration,
and tests in one command.

```bash
python3 bootstrap_pdap.py --target ~/projects/pdap
```

## Quick start

```python
from pdap import RunConfig, run_once

cfg = RunConfig(seed=0, policy_name="PDA")
cfg.env.T = 20
cfg.env.scenario = "S1"          # pure learning
cfg.beam.evaluation_budget = 2000
cfg.daemon.n_sim = 100           # override power-calibrated N for speed

outcome = run_once(cfg)
print(f"Policy:         {outcome.policy_name}")
print(f"Scenario:       {outcome.scenario}")
print(f"Cumulative perf: {outcome.cumulative_performance_expected:.3f}")
print(f"Final competence: {outcome.mean_competence:.3f}")
```

Available scenarios: `S1` (pure learning), `S2` (pure performance), `S3` (mixed),
`S4` (mixed with intrinsic participation), `S5` (purpose shift).

Available policies: `MA`, `LP`, `PAO`, `PDA`, `UAPO`.

## The five assistance policies

Each policy selects among permissible actions using a different principle. All policies are
subject to the **same shared external safety constraints**, and in Condition A, the **same
computational budget**. This makes policy differences attributable to their principles, not
to information or compute asymmetries.

| Policy | Principle | What it is useful for |
|---|---|---|
| **MA** (Maximum Automation) | Substitute as much as possible | Baseline: what pure automation does |
| **LP** (Learning Protection) | Do not substitute for components the predicate `E` marks as essential | Baseline: fixed learning-protection rules |
| **PAO** (Purpose-Aware Optimization) | Optimize the purpose-weighted objective, subject only to shared safety constraints | Isolates the value of *purpose awareness* from *constraint enforcement* |
| **PDA** (Purpose-Dependent Assistance) | Optimize the purpose-weighted objective subject to the full COH constraint hierarchy and the preservation daemon | The framework's proposed policy |
| **UAPO** (Unconstrained Adaptive Performance Optimization) | Maximize task performance, subject only to shared safety constraints | Isolates the value of adaptive assistance from purpose dependence |

The design allows five independent comparisons:

- `MA` vs. `UAPO`: does adaptive performance optimization improve on fixed automation?
- `UAPO` vs. `PAO`: what is the value of incorporating activity purposes?
- `PAO` vs. `PDA`: what is the value of constraint enforcement beyond purpose awareness?
- `LP` vs. `PDA`: what is the value of adaptive rather than fixed learning protection?
- `MA` vs. `PDA`: overall trade-offs between automation and purpose-dependent assistance?

PDA is a **constrained model-predictive (myopic) policy**: it optimizes the one-step
purpose-weighted objective subject to the constraint hierarchy and daemon certification. It
does *not* solve the full finite-horizon planning problem. This is a deliberate
approximation to keep the initial experiment computationally tractable, and it is documented
in `pdap/policies.py:PurposeDependent`.

## Architecture: what is inside

```
pdap/
├── __init__.py        Public API
├── core.py            Purpose, CapabilityState, AssistanceAction, COH object hierarchy,
│                      constraint precedence, interaction state
├── dynamics.py        Bounded stochastic capability transition, engagement models,
│                      learning gain, forgetting, time-since-practice update
├── tasks.py           Task generation, expected and realized performance
├── predicates.py      Essential-learning predicate, learning-outcome matrix (Table A.1),
│                      performance-purpose preservation
├── statistics.py      Clopper–Pearson bound, corrected critical value, power calculation
├── daemon.py          Receding-horizon preservation daemon with extended simulation
├── beam.py            Constrained beam search with three-state feasibility status
├── observation.py     Noisy capability estimator with between-probe propagation
├── policies.py        MA, LP, PAO, PDA, UAPO; PolicyContext
├── environment.py     MDP environment with latent state; policies hold no reference to it
├── runner.py          Main simulation loop; RunOutcome separates verification/effectiveness
├── analysis.py        Pareto frontiers, PAO–PDA decomposition
└── verification.py    Stage-1 beam-vs-exhaustive comparison
```

A full module inventory appears in **Appendix B.2** of the manuscript.

## The essential-learning predicate

The predicate is the computational foundation of the paper's central theoretical claim.
It is defined as:

```
E(a, c_k, p, ℓ, x, s_t) = A_L(p, ℓ, x) · L_{ℓk} · Substitute(a, k) · NeedPractice(k, s_t)
```

Each factor is implemented in `pdap/predicates.py`:

| Factor | Meaning | Implementation |
|---|---|---|
| `A_L` | Learning-purpose activation: is outcome `ℓ` currently governing the activity? | `learning_purpose_activation` |
| `L_{ℓk}` | Learning-outcome matrix: is capability `k` *targeted by* outcome `ℓ`? | `LEARNING_OUTCOME_MATRIX` (Table A.1) |
| `Substitute(a, k)` | Does the action replace the human process on `k`? | `substitute` |
| `NeedPractice(k, s_t)` | Is independent practice still required? | `need_practice` |

The key subtlety: `A_L` makes the constraint *purpose-dependent*. The same task performed
under a learning purpose activates the constraint; under a performance purpose it does not.
Mixed purposes activate it only when the activity's declared specification includes `ℓ` as a
learning requirement, regardless of the performance weight.

`NeedPractice` does not terminate practice merely when a mastery threshold is reached. It
requires evidence of (i) independent completion above threshold on at least two unaided
probes, (ii) transfer to unfamiliar problems, and (iii) delayed retention. Entering a
"consolidation" stage does not by itself satisfy `MasteredAndRetained`.

## The corrected Clopper–Pearson procedure

The preservation daemon certifies an action at a decision point only if the one-sided
Clopper–Pearson lower confidence bound on the local preservation probability exceeds the
threshold:

```
certify(u) iff clopper_pearson_lower(k, N, α) ≥ p_min
```

**Critical correction.** The critical value `k*(N)` is the *smallest* integer whose lower
bound meets the threshold, **not** the largest. Because the Clopper–Pearson lower bound is
non-decreasing in `k`, the largest qualifying value is ordinarily `N`, which would require
every simulated trajectory to succeed.

For the default configuration:

| Parameter | Value |
|---|---|
| `p_min = 1 - ε_local` | 0.90 |
| `α_conf` | 0.05 |
| `N` | 1000 |
| **Corrected `k*(N)`** | **889** (not 1000) |
| `p_1 = p_min + Δ` | 0.92 |
| `β` (type-II) | 0.10 |
| **Power-calibrated `N_sim`** | **1063** |
| Power at that `N_sim` | 0.9012 |

The corrected procedure is implemented in `pdap/statistics.py` and verified in
`examples/verify_statistics.py`.

## Running the Stage-1 verification

Three scripts exercise the reviewer-facing checks:

```bash
# 1. Clopper–Pearson correction: verifies k* = 889, not 1000
python examples/verify_statistics.py

# 2. Beam search vs. exhaustive enumeration on K=2 instances
python examples/verify_beam.py

# 3. Full unit test suite (includes the 889 assertion)
pytest tests/ -v
```

Expected output from `examples/verify_statistics.py`:

```
Corrected critical value k*(N=1000) = 889
Lower bound at k*: 0.9000
Lower bound at N:  0.9512
Required N for power 0.90 at p_1 = 0.92: 1063
Power at that N: 0.9012
OK: Clopper–Pearson critical value and power calibration verified.
```

Expected output from `examples/verify_beam.py`:

```
Match rate: 1.0000
Mean gap:   0.0000
OK: beam search matches exhaustive enumeration.
```

## Running experiments

### Minimal end-to-end example

```bash
python examples/run_minimal.py
```

### Five-policy comparison across the five purpose scenarios

```bash
python examples/run_scenarios.py
```

This prints a compact table of mean performance, mean final competence, and mean assistance
cost for each `(scenario, policy)` pair. Increase `SEEDS` in the script for more reliable
estimates.

### Programmatic experiment

```python
import numpy as np
from pdap import RunConfig, run_once, pareto_frontier

results = {policy: [] for policy in ["MA", "LP", "PAO", "PDA", "UAPO"]}

for policy in results:
    for seed in range(100):
        cfg = RunConfig(seed=seed, policy_name=policy)
        cfg.env.T = 200
        cfg.env.scenario = "S1"        # pure learning
        cfg.daemon.n_sim = None         # use power-calibrated N
        results[policy].append(run_once(cfg))

# Pareto frontier across performance, competence, and constraint violations
points = np.array([
    [np.mean([r.cumulative_performance_expected for r in results[p]]),
     np.mean([r.mean_competence for r in results[p]]),
     -np.mean([r.preservation_violations for r in results[p]])]
    for p in results
])
frontier = pareto_frontier(points, maximize=np.array([True, True, True]))
print("Pareto-optimal policies:", [list(results)[i] for i in frontier])
```

## VS Code development

The repository ships with `.vscode/` configured for immediate use:

| File | Purpose |
|---|---|
| `extensions.json` | Recommends Python, Pylance, debugpy, Ruff |
| `settings.json` | Sets interpreter to `.venv/bin/python`; enables pytest |
| `launch.json` | Four debug configurations (verify scripts, examples, current test) |
| `tasks.json` | Three tasks: run tests, Stage-1 verification, lint |

**First open:**

1. `code ~/projects/pdap`
2. Accept the "Install recommended extensions" prompt
3. `Ctrl+Shift+P` → *Python: Select Interpreter* → `.venv/bin/python`
4. `Ctrl+Shift+P` → *Tasks: Run Test Task* → runs `pytest tests/ -v`
5. `Ctrl+Shift+P` → *Tasks: Run Build Task* → runs both verification scripts
6. Open `examples/verify_statistics.py` and press `F5` to step through the Clopper–Pearson fix

## Common tasks

| Task | Command |
|---|---|
| Install | `pip install -e ".[dev]"` |
| Run all tests | `pytest tests/ -v` |
| Run one test file | `pytest tests/test_statistics.py -v` |
| Verify statistics | `python examples/verify_statistics.py` |
| Verify beam search | `python examples/verify_beam.py` |
| Run example | `python examples/run_minimal.py` |
| Run all scenarios | `python examples/run_scenarios.py` |
| Lint | `ruff check pdap/` |
| Format | `ruff format pdap/` |
| Regenerate lock file | `pip freeze > requirements-lock.txt` |

## What is *not* implemented

The library is honest about its boundaries. Do not treat any of the following as available:

- **Full finite-horizon policy optimization.** PDA is a constrained model-predictive
  (myopic) policy. It optimizes the one-step objective, not the finite-horizon return. A
  dynamic-programming or approximate-value-function implementation is reserved for future
  work.
- **System-wide statistical confidence.** Certification is per-decision. Across repeated
  decisions, the probability of at least one erroneous certification is not controlled.
  Multiple-testing and sequential-inference corrections are reserved for future work.
- **Flourishing measurement.** Only Level-2 developmental proxies (competence, autonomy,
  engagement) are computed. Level-3 flourishing outcomes (long-term well-being, meaning,
  relationships) require independent empirical work.
- **Full A.2 attainment-time algorithm.** `environment._assign_attainment_times` uses a
  `min(T, 50)` placeholder. Production runs should replace it with the iterative
  expected-state prediction in Appendix A.2.
- **Cross-component feasibility proofs.** The beam search never eliminates a
  potentially-feasible partial action, but it cannot *prove* infeasibility for
  cross-component constraints. This is safe (no false negatives) but may be slower than
  necessary on tightly constrained problems.
- **Matched-exposure supplementary analysis.** The library exposes per-cycle exposures so
  that a downstream analysis can match PDA and PAO on total guidance, observation, practice,
  and cost. The analysis itself is not pre-written.
- **COH-specific baseline comparison.** Section 6.9 of the manuscript specifies Baseline A
  (minimal conventional) and Baseline B (feature-matched conventional) controllers. These
  are not yet implemented in the library.

## How this library addresses reviewer concerns

Each reviewer concern raised during the manuscript's development has a concrete, testable
artifact in the library.

| Reviewer concern | Library mechanism | Where to verify |
|---|---|---|
| Clopper–Pearson critical value uses the *largest*, not smallest, `k` | `statistics.critical_value` uses binary search on the non-decreasing lower bound | `examples/verify_statistics.py`; `tests/test_statistics.py::test_critical_value_at_1000_is_889` |
| "Conservative approximation" for attainment prediction is not a lower bound | Removed. Daemon uses extended simulation to `t_achieve`; declines to certify when horizon exceeds `H_ext` | `daemon.PreservationDaemon.certify` |
| True-state leakage into the initial capability estimate | `CapabilityEstimator.initialize` uses `true_C` only to generate a noisy observation; never stores it. `PolicyContext` exposes only estimates and lower bounds | `observation.py`; `environment.py` |
| Observation noise applied inconsistently (every cycle vs. probe-only) | Noise is added only in `CapabilityEstimator.probe`; `propagate` updates between probes with no noise | `observation.py` |
| Learning-outcome matrix not specified | `LEARNING_OUTCOME_MATRIX` implements Table A.1 with the targeted-vs-necessary distinction documented | `predicates.py` |
| Time-since-practice update undefined | `time_since_practice_update` with `h_min` parameter | `dynamics.py` |
| One-step vs. finite-horizon optimization ambiguous | PDA documented as constrained model-predictive; docstring states the approximation | `policies.py:PurposeDependent` |
| Verification and effectiveness outcomes conflated | `RunOutcome` separates verification fields from effectiveness fields | `runner.py` |
| Beam search could prune feasible partial actions | `FeasibilityStatus` distinguishes ProvenInfeasible, PotentiallyFeasible, FeasibleCompletionFound; only ProvenInfeasible is eliminated | `beam.py`; `tests/test_beam.py` |
| Search stabilization ≠ global optimum | Condition B named "search-stabilized"; optimality gap reported on small instances | `beam.py:BeamConfig`; `verification.py` |
| Essential-learning predicate omits purpose | `learning_purpose_activation` makes the predicate explicitly purpose-dependent | `predicates.py`; `tests/test_predicates.py` |
| Practice-need predicate terminates learning too early | `MasteredAndRetained` requires independent completion, transfer, and delayed retention | `predicates.py:need_practice`; `core.py:InteractionState` |
| Attainment prediction beyond local horizon | Extended simulation to `t_achieve`; declines to certify when `t_achieve - t > H_ext` | `daemon.py` |

## Citation

If you use this library in your research, please cite both the manuscript and the software:

**Manuscript** (BibTeX):

```bibtex
@article{wang2026pdap,
  title   = {Purpose-Dependent {AI} Assistance: A Constrained Object Hierarchy
             Theory of Human--{AI} Role Allocation for Learning, Performance,
             and Flourishing},
  author  = {Wang, Hongxue Harris},
  year    = {2026},
  note    = {Manuscript under review}
}
```

**Software** (BibTeX):

```bibtex
@software{wang2026pdapsoftware,
  title   = {pdap: A Python Library for Purpose-Dependent {AI} Assistance Research},
  author  = {Wang, Hongxue Harris},
  year    = {2026},
  url     = {https://github.com/hongxueharriswang/pdap-lib},
  version = {0.1.0}
}
```

## License

This project is released under the **MIT License**. See `LICENSE` for details.

## Contributing

Contributions are welcome. The library is deliberately scoped: its job is to make the
manuscript's theory executable and verifiable, not to be a general-purpose AI assistance
framework. Before opening a pull request, please consider:

- **Reproduction first.** If you are proposing a change to a numerical procedure, include a
  test that reproduces the current behavior and a test that demonstrates the proposed
  behavior.
- **Small instances first.** Any change to the beam search or the statistical procedure
  should be verified against exhaustive enumeration on small instances before being applied
  at scale.
- **No new conceptual commitments.** Additions that extend the framework's theoretical
  scope (e.g., a new policy, a new constraint type) should be accompanied by a manuscript
  revision. Additions that implement existing concepts more accurately or efficiently are
  always welcome.

Suggested workflow:

```bash
# Fork and clone
git clone https://github.com/<your-username>/pdap-lib.git
cd pdap-lib

# Set up
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"

# Verify baseline
pytest tests/ -v
python examples/verify_statistics.py
python examples/verify_beam.py

# Develop
# ... make changes ...
pytest tests/ -v
ruff check pdap/

# Commit
git checkout -b feature/my-change
git commit -am "Describe your change"
git push origin feature/my-change
```

## Contact

**Hongxue Harris Wang**
- GitHub: [@hongxueharriswang](https://github.com/hongxueharriswang)
- Repository: [github.com/hongxueharriswang/pdap-lib](https://github.com/hongxueharriswang/pdap-lib)

For questions about the theory, please refer to the manuscript. For questions about the
implementation, please open an issue.


