# A Researcher's Guide to Purpose-Dependent AI Assistance

**Using the PDAP theory and `pdap` library in your research**

---

## Preface: What this tutorial is for

This tutorial is for researchers who want to use the Purpose-Dependent AI Assistance framework — either to understand it, to run experiments with it, or to extend it. It assumes you have read at least the abstract and introduction of the accompanying manuscript, but it does not assume you have internalized the full theoretical apparatus.

The tutorial has three goals:

1. **Understand the theory.** By the end of Parts 1–4, you should be able to explain the PDAP principle, the COH architecture, and the five policies to a colleague who has not read the paper.
2. **Run experiments.** By the end of Parts 5–8, you should be able to design, execute, and analyze an experiment using the `pdap` library.
3. **Extend the framework.** By the end of Parts 9–11, you should be able to add new capability dimensions, new learning outcomes, new policies, and new task types — and to report the results in a form suitable for publication.

The tutorial is long. You do not need to read it linearly. If you are already familiar with the theory and want to run something, start at Part 2. If you are evaluating the framework for adoption, read Parts 1 and 12. If you are reviewing the manuscript, read Part 10 (common pitfalls).

---

# Part 1: Understanding the theory

## 1.1 The problem: why AI doesn't have a single "right" level of assistance

Consider a student who is learning to write essays. She has access to a language model. What should the model do?

Most AI systems today would answer: "produce the best essay possible, given the prompt." That is the **automation-maximization assumption**: the more the AI does, the better the outcome.

But this is wrong for the student. If the model produces the essay, the student has obtained a good essay and no learning. The essay is not the point — the *writing competence* is the point. Every action that improves the essay by replacing the student's writing process also damages the goal.

The same problem appears elsewhere:

- A physician who accepts AI-generated diagnoses without exercising diagnostic reasoning improves her accuracy today and loses her diagnostic skill over years.
- A programmer who accepts AI-generated code without ever writing code loses the ability to write code.
- A person who delegates the composition of a letter to an AI loses the intrinsic goods of reflection, care, and agency that letter-writing carries.

In each case, the AI action is **the same action** — generate text or code or diagnoses. But its valence depends entirely on **why the human is doing the activity**:

- If the purpose is *producing a result*, the action is appropriate.
- If the purpose is *developing a capability*, the same action is inappropriate.
- If the purpose is *intrinsic participation*, the same action may be inappropriate for a third reason.

This is the central empirical and normative observation that the PDAP framework formalizes.

## 1.2 The PDAP principle

The manuscript's central claim is:

> **Purpose-Dependent Assistance Principle (PDAP).** The appropriate nature, scope, and degree of AI assistance in any human activity should be determined by the purposes of that activity, with priority given to human capability development when learning is intended, effective and responsible execution when performance is intended, and meaningful human participation when the activity itself contributes intrinsically to human flourishing.

Read this carefully. It is not a prohibition on automation. It is a **mapping requirement**: assistance policy must be indexed to purpose. The same activity may require fundamentally different policies under different purposes.

The principle has three parts:

1. **Purpose-relative permissibility.** Some actions are permissible under one purpose and impermissible under another.
2. **Capability-dependent delegation.** AI substitution may improve immediate performance while changing opportunities for capability development, preservation, or transformation.
3. **Constrained long-term optimization.** Among the permissible actions, a policy selects the one that best serves the purpose-weighted objective over time.

## 1.3 The three purposes

The framework distinguishes three purposes:

- **Learning.** The activity is pursued for the sake of developing the capacity to perform it. The learning *is* the point.
- **Performance.** The activity is pursued for the sake of its output. The output is the point.
- **Intrinsic participation.** The activity is valued as an end in itself, not merely as a means to an output. The participation *is* the point.

Most real activities are mixed. A medical student assisting in an emergency is learning and performing at the same time. A hobbyist learning to paint is learning and participating intrinsically.

The framework represents mixed purposes as a **purpose vector** $(p_L, p_P, p_I)$ with $p_L + p_P + p_I = 1$. This vector does not determine permissibility — it determines the relative weights of the objectives *within the permissible set*. Hard safety constraints (patient safety, legal responsibility, fundamental rights) are evaluated independently and take precedence.

## 1.4 The three forms of AI involvement

The framework distinguishes three functionally defined forms of AI involvement:

- **Content generation.** The AI produces material (text, code, images, decisions) used as output or input.
- **Interactive guidance.** The AI provides instruction, feedback, prompts, or scaffolding supporting the human's own performance.
- **Task substitution.** The AI performs the activity, or a constitutive component, in place of the human.

These are **functional roles relative to purpose**, not mutually exclusive technical operations. Generating a block of code is *content generation* if the student is asked to critique it, and *task substitution* if the student is supposed to write the code.

The key insight is that the appropriateness of each form **varies** with purpose:

| Form | Learning | Performance | Intrinsic |
|---|---|---|---|
| Content generation | Appropriate when pedagogically framed; inappropriate when it supplies the answer | Appropriate | Generally inappropriate unless it enables participation |
| Interactive guidance | Appropriate | Appropriate | Appropriate only if it deepens engagement |
| Task substitution | Inappropriate when it replaces essential learning | Appropriate subject to preservation | Inappropriate unless necessary for participation |

## 1.5 The COH architecture

The framework separates three structures:

- **Structure A: the COH object hierarchy.** A compositional hierarchy of six components: the human-state interface, the AI assistance system, the activity representation, the capability model, the constraint controller, and the monitoring subsystem.
- **Structure B: the normative constraint hierarchy.** Four precedence levels: hard safety/rights/responsibility, activity-purpose integrity, capability preservation, and purpose-weighted optimization.
- **Structure C: AI assistance policies.** Decision procedures that select among the actions deemed permissible by Structure B.

The compositional hierarchy is *what the system is composed of*. The normative hierarchy is *which constraints take precedence*. The policies are *how the system decides*. These are not the same kind of structure, and the framework's central theoretical move is to separate them.

## 1.6 The capability dynamics model

The framework's dynamic core is the capability state $\mathbf{C}_t \in [0,1]^K$, where $K$ is the number of capability dimensions. The transition is:

$$\mathbf{C}_{t+1} = \Pi_{[0,1]^K}[\mathbf{C}_t + \mathbf{G}_t - \mathbf{D}_t + \mathbf{T}_t + \boldsymbol{\epsilon}_t]$$

where:

- $\mathbf{G}_t$ is the **learning gain**: gains through meaningful practice, engaged guidance, and observational exposure.
- $\mathbf{D}_t$ is the **deterioration**: forgetting and disuse, increasing in the duration since last exercise.
- $\mathbf{T}_t$ is the **capability acquisition**: development of new competencies through AI collaboration.
- $\boldsymbol{\epsilon}_t$ is unmodeled variation.

The framework distinguishes three capability outcomes:

- **Development:** acquiring or improving abilities.
- **Preservation:** maintaining abilities that remain important for independent performance, oversight, or future learning.
- **Transformation:** replacing or supplementing existing abilities with new competencies adapted to the human–AI configuration.

A physician who no longer memorizes drug interactions but can critically evaluate AI recommendations is **transformed**, not simply deskilled. But a physician who can no longer detect a polyp without AI assistance has a **preservation failure**, because the capability matters exactly when the AI is unavailable or wrong.

## 1.7 What the framework does and does not claim

The framework makes strong claims and is honest about what it does not claim.

**It claims:**
- Purpose-indexed permissibility is a well-defined formal object.
- The same AI action can have opposite valence under different purposes.
- Capability dynamics under assistance has predictable structural features.
- COH provides a coherent architecture for enforcing purpose-indexed constraints.
- The framework's hypotheses are testable.

**It does not claim:**
- That PDA outperforms all other policies on all outcomes. PDA may deliberately sacrifice immediate performance for retention.
- That the computational experiments reported in Stage 1 (verification) substitute for the Stage 3 (full simulation) experiments.
- That flourishing is measured by the current simulation. Only Level-2 developmental proxies are computed.
- That COH is superior to every alternative constraint substrate. This is an empirical hypothesis (H7), not an assumption.

Keep these limits in mind as you design experiments. They are also listed as pitfalls in Part 10.

---

# Part 2: Your first experiment

## 2.1 Installation

```bash
# Clone or bootstrap the library
git clone https://github.com/hongxueharriswang/pdap-lib.git
cd pdap-lib

# Set up environment
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -e ".[dev]"

# Verify the installation
pytest tests/ -q
```

If `pytest` reports all tests passing, you are ready. If it reports failures, run `python examples/verify_statistics.py` and `python examples/verify_beam.py` to isolate the failure.

## 2.2 Running the minimal example

```bash
python examples/run_minimal.py
```

Expected output (approximately):

```
Policy:                    PDA
Seed:                      0
Scenario:                  S1
Cumulative perf (expected): 12.345
Mean final competence:      0.623
Mean practice:              0.412
Mean assistance cost:       0.287
```

What just happened:

1. The environment generated a latent capability state $\mathbf{C}_0$ from a Beta(2,2) distribution, truncated to $[0.1, 0.9]$.
2. The capability estimator received a **noisy observation** of $\mathbf{C}_0$ (never the true value).
3. For 20 cycles, the environment generated a task, the policy selected an action, the action was applied, and capability was updated.
4. At the end, the cumulative performance, final competence, practice, and assistance cost were reported.

The policy was PDA — Purpose-Dependent Assistance — with the constraint hierarchy and preservation daemon active.

## 2.3 Understanding the output

The `RunOutcome` dataclass has two kinds of fields, reflecting the framework's separation of **verification** from **effectiveness**.

**Verification fields** (does the constraint machinery work?):

- `constraint_verification_agreement` — percentage of decisions where the policy's constraint evaluation matched ground truth.
- `false_permit_rate` — percentage of actions incorrectly permitted.
- `false_prohibit_rate` — percentage of actions incorrectly prohibited.

**Effectiveness fields** (does the policy produce useful outcomes?):

- `cumulative_performance_expected` — sum of expected task performance across cycles.
- `cumulative_performance_realized` — sum of realized task performance, sampling AI errors.
- `mean_competence` — mean of final capability state.
- `final_competence` — the full capability vector at the end.
- `preservation_violations` — count of cycles where a mandatory capability fell below threshold.
- `development_obligation_failures` — count of development targets not achieved.
- `mean_practice` — average human practice allocation.
- `mean_assistance_cost` — average assistance intensity.

Report both kinds of fields when publishing. Reporting only effectiveness fields hides whether the machinery works. Reporting only verification fields ignores what the machinery produces.

## 2.4 Running the five-policy comparison

```bash
python examples/run_scenarios.py
```

This prints a table like:

```
scenario  policy      perf      comp      cost
----------------------------------------------
S1        MA         18.234     0.521     0.723
S1        LP         15.678     0.698     0.312
S1        PAO        16.123     0.654     0.398
S1        PDA        16.890     0.712     0.345
S1        UAPO       18.201     0.518     0.731
S1        MA         17.891     0.634     0.689
...
```

Each row shows the mean over `SEEDS` seeds (default 3). Even with 3 seeds, you can see the pattern:

- **MA** and **UAPO** achieve the highest performance but the lowest final competence.
- **LP** and **PDA** achieve higher competence at the cost of performance.
- **PAO** sits between — purpose awareness without preservation constraints.

This is the pattern the framework predicts. Full runs with `SEEDS = 100` will produce more reliable estimates.

## 2.5 Running the Stage-1 verification

```bash
python examples/verify_statistics.py
python examples/verify_beam.py
pytest tests/ -v
```

`verify_statistics.py` confirms the corrected Clopper–Pearson procedure:

```
Corrected critical value k*(N=1000) = 889
Lower bound at k*: 0.9000
Required N for power 0.90 at p_1 = 0.92: 1063
Power at that N: 0.9012
OK: Clopper–Pearson critical value and power calibration verified.
```

`verify_beam.py` confirms the beam search matches exhaustive enumeration on small instances:

```
Match rate: 1.0000
Mean gap:   0.0000
OK: beam search matches exhaustive enumeration.
```

These results are Stage-1 verification (Section 6.11 and Appendix B.4 of the manuscript). They establish that the constraint and statistical machinery operate as intended on small instances where exact ground truth is available. They do **not** substitute for the Stage 3 comparisons that test the framework's substantive hypotheses.

---

# Part 3: Understanding the five policies

## 3.1 Why five policies and not two

A natural first experiment would compare "AI does everything" against "AI does nothing." But that comparison is uninformative, because it conflates several distinct differences:

- **Purpose awareness:** does the policy know what the human is trying to do?
- **Constraint enforcement:** does the policy restrict actions based on purpose?
- **Adaptation:** does the policy respond to state (competence, purpose shifts, AI reliability)?
- **Information access:** does the policy know more than the alternatives?

The five policies decompose these differences:

| Policy | Purpose-aware? | Constraints enforced? | Adaptive? |
|---|---|---|---|
| MA | No | No | No |
| LP | Partially (fixed rule) | Fixed preservation | Limited |
| PAO | Yes | No (only shared safety) | Yes |
| PDA | Yes | Full hierarchy + daemon | Yes |
| UAPO | No | No (only shared safety) | Yes |

This design allows you to attribute observed differences to the correct cause:

- MA vs. UAPO: value of adaptive performance optimization.
- UAPO vs. PAO: value of purpose awareness.
- PAO vs. PDA: value of constraint enforcement.
- LP vs. PDA: value of adaptive over fixed learning protection.
- MA vs. PDA: overall trade-offs.

## 3.2 What each policy is for

**MA (Maximum Automation).** Substitutes as much as possible. No guidance, no observation, no preservation. This is the "pure automation" baseline. It is useful for showing what happens when the AI does everything.

**LP (Learning Protection).** Uses a fixed rule: do not substitute for components that the essential-learning predicate marks as essential. Otherwise, substitute at 0.5. Provides guidance and observation. This is the "naive learning protection" baseline. It is useful for showing that adaptive protection (PDA) outperforms fixed protection (LP) on retention, because LP cannot distinguish a learner who needs practice from one who does not.

**PAO (Purpose-Aware Optimization).** Optimizes the same purpose-weighted objective as PDA, but subject only to shared external safety constraints. This is the "purpose awareness without COH constraints" baseline. It is the most important comparison for the framework's central claim, because it isolates the value of the constraint hierarchy from the value of purpose awareness per se.

**PDA (Purpose-Dependent Assistance).** The framework's proposed policy. Full constraint hierarchy, preservation daemon, purpose-weighted optimization within the permissible set. It is a **constrained model-predictive (myopic) policy**: it optimizes the one-step objective, not the finite-horizon return.

**UAPO (Unconstrained Adaptive Performance Optimization).** Maximizes task performance subject only to shared safety constraints. This is the "no purpose awareness, adaptive" baseline. It is useful for showing that purpose awareness matters when learning and performance conflict.

## 3.3 A worked comparison

Consider the pure-learning scenario S1. The framework predicts:

- **MA** achieves high immediate performance and low final competence, because substitution removes practice.
- **UAPO** achieves high performance and low competence for the same reason.
- **PAO** achieves moderate performance and moderate competence: it knows about learning but does not enforce preservation.
- **PDA** achieves lower immediate performance but higher final competence: it enforces preservation.
- **LP** achieves higher competence than MA but lower than PDA, because it cannot adapt to the learner's state.

This is the pattern the example script shows. To verify it reliably, run with 100 seeds:

```python
import numpy as np
from pdap import RunConfig, run_once

POLICIES = ["MA", "LP", "PAO", "PDA", "UAPO"]

results = {p: {"perf": [], "comp": [], "viol": []} for p in POLICIES}
for p in POLICIES:
    for seed in range(100):
        cfg = RunConfig(seed=seed, policy_name=p)
        cfg.env.T = 200
        cfg.env.scenario = "S1"
        cfg.daemon.n_sim = None  # power-calibrated
        out = run_once(cfg)
        results[p]["perf"].append(out.cumulative_performance_expected)
        results[p]["comp"].append(out.mean_competence)
        results[p]["viol"].append(out.preservation_violations)

for p in POLICIES:
    print(f"{p:6s}  perf={np.mean(results[p]['perf']):7.3f}  "
          f"comp={np.mean(results[p]['comp']):.3f}  "
          f"viol={np.mean(results[p]['viol']):.1f}")
```

## 3.4 The nonbinding-constraint equivalence

A useful theoretical property: if the unconstrained purpose-aware optimum already satisfies the PDA constraints, then PDA and PAO choose the same action. This is Proposition 4 in the manuscript.

The simulation decomposes PAO–PDA differences into two components:

- **Constraint-attributable:** differences caused by PDA's constraints rejecting the PAO optimum.
- **Search-approximation:** differences caused by the beam search failing to find the optimal action.

To compute this decomposition, compare PAO and PDA against exact enumeration on small instances where enumeration is tractable:

```python
from pdap import decompose_pao_pda, verify_beam_against_exhaustive

# On small instances, run PAO, PDA, and exact enumeration
# ... (measure outcomes) ...
decomp = decompose_pao_pda(outcomes_pao, outcomes_pda, exact_pda)
print(f"Total gap:              {decomp['total_gap']:.4f}")
print(f"Constraint-attributable: {decomp['constraint_component']:.4f}")
print(f"Search-approximation:    {decomp['approximation_component']:.4f}")
```

If the search-approximation component is large, your comparison is contaminated by beam-search error. If it is small, the total gap is genuinely attributable to constraints.

---

# Part 4: Configuring an experiment

## 4.1 The `RunConfig` object

Every experiment starts with a `RunConfig`. It has seven fields:

```python
from pdap import (
    RunConfig, EnvConfig, DynamicsParams, ObservationConfig,
    TaskConfig, DaemonConfig, BeamConfig,
)

cfg = RunConfig(
    env=EnvConfig(T=200, scenario="S1", w_crit=0.5, r_ai_mean=0.85),
    dynamics=DynamicsParams(),
    obs=ObservationConfig(sigma_obs=0.05, probe_interval=10),
    task=TaskConfig(m_min=2, m_max=4),
    daemon=DaemonConfig(n_sim=None),  # None => power-calibrated
    beam=BeamConfig(condition="A", evaluation_budget=5000),
    seed=0,
    policy_name="PDA",
)
```

You rarely need to override all seven. The defaults are chosen to be reasonable starting points. Override what your experiment needs.

## 4.2 Choosing a purpose scenario

Five scenarios are pre-registered:

```python
from pdap import purpose_from_scenario

# S1: pure learning
p = purpose_from_scenario("S1", t=0, T=200)  # -> Purpose(1.0, 0.0, 0.0)

# S2: pure performance
p = purpose_from_scenario("S2", t=0, T=200)  # -> Purpose(0.0, 1.0, 0.0)

# S3: mixed learning-performance
p = purpose_from_scenario("S3", t=0, T=200)  # -> Purpose(0.5, 0.5, 0.0)

# S4: mixed with intrinsic participation
p = purpose_from_scenario("S4", t=0, T=200)  # -> Purpose(0.4, 0.3, 0.3)

# S5: purpose shift at T/2
p = purpose_from_scenario("S5", t=50, T=200)  # -> Purpose(0.8, 0.2, 0.0)
p = purpose_from_scenario("S5", t=150, T=200)  # -> Purpose(0.2, 0.8, 0.0)
```

Set the scenario in the environment config:

```python
cfg.env.scenario = "S5"
```

S5 is the most distinctive scenario for the framework. The framework predicts that PDA will change its assistance configuration in response to the purpose shift, whereas fixed-policy baselines will not. This is H6, and it is the experiment that most directly tests the framework's central claim.

## 4.3 Choosing a capability state

The initial capability state is drawn from Beta(2,2) truncated to $[0.1, 0.9]$:

```python
import numpy as np

# Beta(2,2) mean = 0.5; truncated to [0.1, 0.9]
# Concentration 20 keeps draws near the mean
cfg.env.r_ai_mean = 0.85
cfg.env.r_ai_concentration = 20.0
```

To use a different initial distribution, override `PDAEnvironment.reset` after creating the environment (this is an advanced pattern; see Part 9.6).

## 4.4 Choosing task parameters

Tasks are generated with 2–4 required capabilities:

```python
cfg.task.m_min = 2
cfg.task.m_max = 4
```

Reducing `m_max` to 2 makes tasks simpler and the beam search faster. Increasing it to 5 or 6 makes tasks richer but the beam search substantially slower (the action space grows as $3^{3m}$).

## 4.5 Choosing AI reliability

The mean AI reliability is drawn from Beta with mean `r_ai_mean` and concentration `r_ai_concentration`:

```python
cfg.env.r_ai_mean = 0.85  # high reliability
cfg.env.r_ai_concentration = 20.0  # moderate variance
```

To study the effect of reliability, run the same experiment at multiple reliability levels:

```python
for r_ai_mean in [0.70, 0.85, 0.95]:
    cfg.env.r_ai_mean = r_ai_mean
    # ... run experiment ...
```

The framework predicts that PDA's cost (sacrificed immediate performance) decreases as AI reliability increases, because high reliability makes the assisted alternative more attractive.

## 4.6 Choosing the dynamics parameters

The `DynamicsParams` object controls the learning and forgetting rates:

```python
from pdap import DynamicsParams
import numpy as np

cfg.dynamics = DynamicsParams(
    alpha=np.full(6, 0.20),      # practice learning rate
    beta=np.full(6, 0.30),       # guidance effectiveness
    chi=np.full(6, 0.10),        # observational learning
    lambda_forget=0.05,          # forgetting rate
    tau_0=20.0,                  # forgetting time constant
    phi_displace=0.7,            # practice displacement by substitution
    engagement_model="A",        # monotonic (A) or inverted-U (B)
    sigma_proc=0.02,             # process noise
)
```

These parameters are calibrated to produce realistic dynamics on the $T=200$ horizon. They are **not** estimated from data, and you should not treat them as empirically calibrated. If your research question depends on the specific magnitudes, run a sensitivity analysis (Part 6.8).

## 4.7 Choosing the daemon configuration

The daemon configuration controls the preservation monitor:

```python
from pdap import DaemonConfig

cfg.daemon = DaemonConfig(
    p_min=0.90,               # minimum preservation probability (1 - ε_local)
    alpha_conf=0.05,          # one-sided significance level
    delta=0.02,               # practical margin for power calculation
    beta=0.10,                # type-II target (power = 0.90)
    local_horizon=50,         # H in the receding-horizon monitor
    extended_horizon=500,     # H_ext for extended attainment simulation
    n_sim=None,               # None => power-calibrated N_sim ≈ 1063
    preserve_threshold=0.6,   # S_c
)
```

**Do not set `n_sim=50` for certification.** With $N=50$, even perfect observation of 50 successes gives a 95% lower bound of $0.05^{1/50} \approx 0.942$, which does not certify $p \geq 0.90$. The power-calibrated $N_{\text{sim}}$ is around 1063. Override `n_sim` only for fast CI runs or debugging.

## 4.8 A worked configuration

Here is a complete configuration for a study of learning protection under high AI reliability:

```python
from pdap import (
    RunConfig, EnvConfig, DynamicsParams, DaemonConfig, BeamConfig,
    ObservationConfig, TaskConfig,
)
import numpy as np

def make_config(seed: int, policy: str, r_ai_mean: float = 0.95) -> RunConfig:
    return RunConfig(
        env=EnvConfig(T=200, scenario="S1", r_ai_mean=r_ai_mean),
        dynamics=DynamicsParams(),
        obs=ObservationConfig(sigma_obs=0.05, probe_interval=10),
        task=TaskConfig(m_min=2, m_max=4),
        daemon=DaemonConfig(n_sim=None),  # power-calibrated
        beam=BeamConfig(condition="A", evaluation_budget=5000),
        seed=seed,
        policy_name=policy,
    )
```

This is what most of your experiments will look like: override `env.scenario`, `env.r_ai_mean`, and `policy_name`; keep everything else at defaults.

---

# Part 5: The essential-learning predicate in depth

## 5.1 What the predicate does

The essential-learning predicate decides whether an AI action substitutes for the *essential learning process* required by the current learning outcome. It is the computational foundation of the framework's central claim: that the same action can be permissible under one purpose and impermissible under another.

The predicate is:

$$E(a, c_k, p, \ell, x, s_t) = A_L(p, \ell, x) \cdot L_{\ell k} \cdot \text{Substitute}(a, k) \cdot \text{NeedPractice}(k, s_t)$$

When $E = 1$, the action $a$ is prohibited under the current state.

## 5.2 The learning-outcome matrix

The matrix $L_{\ell k}$ encodes which capabilities are *targeted by* each learning outcome. It is implemented as:

```python
from pdap import LEARNING_OUTCOME_MATRIX, LEARNING_OUTCOMES

print(LEARNING_OUTCOMES)
# ('algorithm_design', 'procedural_implementation',
#  'perceptual_diagnosis', 'creative_composition')

print(LEARNING_OUTCOME_MATRIX)
# [[1 0 0 1 0 1]
#  [0 1 0 1 0 0]
#  [1 0 1 1 0 0]
#  [0 0 0 1 0 1]]
```

The columns correspond to the six capability dimensions:

1. Declarative knowledge
2. Procedural skill
3. Perceptual discrimination
4. Metacognitive monitoring
5. Supervisory oversight
6. Creative generation

Row `algorithm_design` has 1s at columns 0, 3, and 5: algorithm design *targets* declarative knowledge, metacognitive monitoring, and creative generation. It does *not* target procedural implementation (column 1) — a student designing an algorithm may well use AI-generated boilerplate without undermining the intended learning.

**Crucially, the matrix distinguishes capabilities that are *targeted by* the learning outcome from capabilities that are merely *necessary to perform* the task.** Reading comprehension is necessary for all four tasks, but it is not a learning outcome for any of them. If reading comprehension were in column 1, we would incorrectly prohibit AI assistance that reads text to the student — even though reading is not what the student is supposed to be learning.

## 5.3 Purpose activation

The factor $A_L$ depends on the purpose. For pure learning, it is 1. For pure performance, it is 0. For mixed purposes, it depends on whether the activity's **declared specification** includes the learning outcome as a learning requirement:

```python
from pdap import Purpose, learning_purpose_activation

# Pure learning
p_learn = Purpose(1.0, 0.0, 0.0)
assert learning_purpose_activation(p_learn, outcome_idx=0, declared_learning_requirement=False) == 1

# Pure performance
p_perf = Purpose(0.0, 1.0, 0.0)
assert learning_purpose_activation(p_perf, outcome_idx=0, declared_learning_requirement=True) == 0

# Mixed: depends on declared requirement
p_mixed = Purpose(0.5, 0.5, 0.0)
assert learning_purpose_activation(p_mixed, outcome_idx=0, declared_learning_requirement=True) == 1
assert learning_purpose_activation(p_mixed, outcome_idx=0, declared_learning_requirement=False) == 0
```

This is the fix from a later revision of the manuscript. An earlier version simply checked $p_L > 0$, which was too permissive: any nonzero learning weight would activate the constraint, even if the activity was primarily for performance.

## 5.4 Practice need

The factor `NeedPractice` prevents premature termination of learning. It is 1 (practice still needed) unless `MasteredAndRetained` is satisfied:

```python
from pdap import InteractionState, need_practice

s = InteractionState()
assert need_practice(s) == 1  # nothing mastered yet

s.probes_above_mastery = 2  # two unaided probes above threshold
assert need_practice(s) == 1  # transfer not yet demonstrated

s.transfer_passed = True
assert need_practice(s) == 1  # retention not yet demonstrated

s.retention_passed = True
assert need_practice(s) == 0  # mastered and retained
```

The three requirements — mastery, transfer, retention — are not arbitrary. An earlier version of the predicate used only the mastery threshold $\tau_{\text{mastery}} = 0.85$, which terminated learning as soon as the learner passed two unaided probes. But passing two probes does not establish durable learning. The revised predicate requires transfer (performance on unfamiliar problems) and retention (delayed performance) as well.

## 5.5 A worked example

Consider a student learning algorithm design. The AI proposes to generate a complete algorithm.

```python
from pdap import (
    AssistanceAction, InteractionState, K, PredicateParams, Purpose,
    action_prohibited,
)

# AI generates a complete algorithm
action = AssistanceAction(
    s=(1.0,) * K,  # full substitution on all capabilities
    g=(0.0,) * K,
    o=(0.0,) * K,
)

# Student is in the initial learning stage; no mastery yet
interaction = InteractionState()

# Pure learning purpose, learning outcome = algorithm design
purpose = Purpose(1.0, 0.0, 0.0)
outcome_idx = 0  # algorithm_design

prohibited = action_prohibited(
    action=action, purpose=purpose, outcome_idx=outcome_idx,
    declared_learning_requirement=True, interaction=interaction,
    params=PredicateParams(),
)
print(prohibited)  # True
```

The action is prohibited. Now consider the same action after the student has mastered and retained the capability:

```python
interaction.probes_above_mastery = 2
interaction.transfer_passed = True
interaction.retention_passed = True

prohibited = action_prohibited(
    action=action, purpose=purpose, outcome_idx=outcome_idx,
    declared_learning_requirement=True, interaction=interaction,
    params=PredicateParams(),
)
print(prohibited)  # False
```

The action is now permitted. The same AI operation is appropriate *after* independent practice, because the comparison and reflection it enables no longer displace an essential learning process.

This is the state-dependence the framework emphasizes. The predicate is not a property of the action alone; it is a property of the action *in the interaction state*.

## 5.6 Customizing the predicate

The predicate is implemented in `pdap/predicates.py`. You may want to customize it for your research:

**Different learning-outcome matrix.** If your research involves a different task domain, you will need a different matrix. The matrix must be a $|\mathcal{L}| \times K$ integer array, and the values must be in $\{0, 1\}$. Populate it from expert-defined outcome descriptions, not from the task's requirements.

**Different practice-need predicate.** If your domain has a different notion of mastery, override `need_practice` to check for domain-specific evidence. For example, a clinical domain might require satisfactory performance on a standardized patient assessment rather than on unaided probes.

**Different activation rule.** For mixed purposes, the current rule activates the constraint only if the declared specification includes the learning outcome. An alternative rule would activate whenever the learning weight exceeds a threshold. Both are defensible; the choice should be pre-registered and justified.

To customize, either subclass the predicate functions or modify them in place:

```python
# In a custom script
import pdap.predicates as pred

# Example: require three unaided probes instead of two
def custom_need_practice(interaction):
    return 0 if (interaction.probes_above_mastery >= 3
                 and interaction.transfer_passed
                 and interaction.retention_passed) else 1

pred.need_practice = custom_need_practice
```

This is a monkey-patch, which is convenient for exploration but dangerous for publication. For publishable work, fork the library or submit a pull request.

---

# Part 6: The capability dynamics model in depth

## 6.1 The state variables

The capability state has three components:

- $\mathbf{C}_t$: actual competence level, in $[0,1]^K$.
- $\mathbf{R}_t$: contextual relevance, in $[0,1]^K$.
- $\mathbf{K}_t$: criticality for safety, autonomy, or responsibility, in $[0,1]^K$.

The preservation set is $\mathcal{P}_{\text{mandatory}} = \{k : K_{t,k} \geq w_{\text{crit}}\}$. It is determined by criticality, not by relevance alone. A skill can remain intact while becoming less relevant; obsolescence is not capability loss.

## 6.2 The transition equation

The full transition is:

$$\mathbf{C}_{t+1} = \Pi_{[0,1]^K}[\mathbf{C}_t + \mathbf{G}_t - \mathbf{D}_t + \mathbf{T}_t + \boldsymbol{\epsilon}_t]$$

Each term is implemented in `pdap/dynamics.py`:

```python
from pdap import transition, DynamicsParams
import numpy as np

dynamics = DynamicsParams()
rng = np.random.default_rng(0)

C = np.array([0.5] * 6)
tau = np.array([0.0] * 6)
q = np.array([1, 1, 0, 0, 0, 0])  # task requires capabilities 0 and 1
e = np.array([0.4, 0.4, 0.0, 0.0, 0.0, 0.0])  # effort allocation

from pdap import AssistanceAction
action = AssistanceAction(
    s=(0.5, 0.5, 0.0, 0.0, 0.0, 0.0),
    g=(0.5, 0.5, 0.0, 0.0, 0.0, 0.0),
    o=(0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
)

C_next, tau_next = transition(C, tau, q, e, action, dynamics, rng)
print(C_next)  # capabilities updated
print(tau_next)  # disuse clocks updated
```

## 6.3 Learning gains

The learning-gain function is:

$$G_{k,t} = (1 - C_{k,t})[\alpha_k h_{k,t} + \beta_k g_{k,t} m_{k,t} + \chi_k o_{k,t}]$$

where:

- $\alpha_k$ is the coefficient on meaningful practice.
- $\beta_k$ is the coefficient on guidance, weighted by metacognitive engagement $m_{k,t}$.
- $\chi_k$ is the coefficient on observational exposure.

The $(1 - C_{k,t})$ factor captures diminishing returns: as competence grows, the marginal gain from additional practice declines.

**Guidance contributes to learning only when it is accompanied by engagement.** A learner who passively reads AI explanations without attempting to use them learns little. A learner who engages with the explanation — by attempting retrieval, self-explanation, or error monitoring — learns much more. This is implemented via the engagement term $m_{k,t}$.

## 6.4 Forgetting

Forgetting is:

$$D_{k,t} = \lambda_{\text{forget}} \cdot C_{k,t} \cdot (1 - e^{-\tau_{k,t}/\tau_0})$$

where $\tau_{k,t}$ is the duration since last exercise. This function increases with duration of disuse, up to a bounded rate $\lambda_{\text{forget}}$. It is **not** $\lambda C e^{-\tau/\tau_0}$, which would have been a decreasing function — an error corrected during the manuscript's development.

The disuse clock is updated as:

$$\tau_{k,t+1} = \begin{cases} 0 & \text{if } h_{k,t} \geq h_{\min} \\ \tau_{k,t} + 1 & \text{otherwise} \end{cases}$$

with $h_{\min} = 0.1$ by default. If a capability receives sufficient practice, the clock resets; otherwise it increments.

## 6.5 Practice allocation

Practice allocation is:

$$h_{k,t} = q_{k,t} \cdot e_{k,t} \cdot (1 - \phi_{\text{displace}} \cdot s_{k,t})$$

where:

- $q_{k,t} \in \{0, 1\}$ indicates whether the task requires capability $k$.
- $e_{k,t} \in [0, 1]$ is the human's effort allocation, subject to $\sum_k e_{k,t} \leq B_t$.
- $s_{k,t} \in [0, 1]$ is the AI substitution intensity.
- $\phi_{\text{displace}}$ is the practice-displacement coefficient.

The displacement coefficient $\phi_{\text{displace}} = 0.7$ means that full substitution removes 70% of the practice that would have occurred. It is not 1.0, because substitution sometimes leaves residual engagement — the human may still read the AI output, evaluate it, or compare it to their own attempt.

## 6.6 Engagement models

Two engagement models are available:

**Model A (monotonic):**
$$m_{k,t} = \sigma(\mu_0 + \mu_1 h_{k,t} + \mu_2 g_{k,t} - \mu_3 s_{k,t})$$

Engagement increases with practice and guidance, decreases with substitution.

**Model B (inverted-U):**
$$m_{k,t} = \sigma(\mu_0 + \mu_1 h_{k,t} + \mu_2 g_{k,t}(1 - g_{k,t}) - \mu_3 s_{k,t})$$

Engagement is highest at intermediate guidance, capturing over-scaffolding effects.

The framework does not claim one model is correct. Both are tested in the simulation, and your research should report both:

```python
for model in ["A", "B"]:
    cfg.dynamics.engagement_model = model
    # ... run experiment ...
```

## 6.7 A worked comparison

Consider a learner with initial competence 0.3 across all dimensions. Compare three assistance strategies over 200 cycles under pure learning:

- **No assistance:** $s = g = o = 0$.
- **Guidance only:** $s = 0$, $g = 0.5$, $o = 0.5$.
- **Substitution:** $s = 1$, $g = o = 0$.

```python
from pdap import (
    AssistanceAction, DynamicsParams, K, transition,
)
import numpy as np

dynamics = DynamicsParams()
rng = np.random.default_rng(0)
C = np.full(K, 0.3)
tau = np.zeros(K)
q = np.ones(K, dtype=int)
e = np.full(K, 0.1)

for label, action in [
    ("no assistance", AssistanceAction((0,)*K, (0,)*K, (0,)*K)),
    ("guidance", AssistanceAction((0,)*K, (0.5,)*K, (0.5,)*K)),
    ("substitution", AssistanceAction((1,)*K, (0,)*K, (0,)*K)),
]:
    C_sim, tau_sim = C.copy(), tau.copy()
    for _ in range(200):
        C_sim, tau_sim = transition(C_sim, tau_sim, q, e, action, dynamics, rng)
    print(f"{label:14s}  final mean competence = {C_sim.mean():.3f}")
```

Expected output (approximately):

```
no assistance   final mean competence = 0.412
guidance        final mean competence = 0.678
substitution    final mean competence = 0.287
```

The substitution case shows capability *decline*: the learner's capability was 0.3 and fell to 0.287 because substitution removed practice and forgetting outpaced any residual learning. This is the deskilling pathway the framework formalizes.

## 6.8 Sensitivity analysis

The dynamics parameters are not estimated from data. Your research should report sensitivity to them:

```python
import numpy as np
from pdap import RunConfig, run_once

for alpha in [0.10, 0.20, 0.30]:
    for lam in [0.01, 0.05, 0.10]:
        cfg = RunConfig(seed=0, policy_name="PDA")
        cfg.env.T = 100
        cfg.env.scenario = "S1"
        cfg.dynamics.alpha = np.full(6, alpha)
        cfg.dynamics.lambda_forget = lam
        cfg.daemon.n_sim = 100  # faster for sweep
        out = run_once(cfg)
        print(f"alpha={alpha:.2f} lambda={lam:.2f} comp={out.mean_competence:.3f}")
```

Report the *direction* and *robustness* of your findings across this sweep, not just the values at the default parameters.

---

# Part 7: The preservation daemon and statistical certification

## 7.1 What the daemon does

The preservation daemon is a **receding-horizon risk monitor**. At each decision point, it simulates forward trajectories under a candidate action and certifies the action only if the estimated preservation probability exceeds a threshold.

It is not a certifier of the **global** preservation constraint over the full horizon $[t_j^{\text{achieve}}, T]$. It enforces a **local** constraint over a receding horizon $[t, t + H_t]$. The distinction matters because a local guarantee does not compose into a global one without additional assumptions.

The global constraint is evaluated in post-hoc analysis: after the run completes, check whether $C_j(t) \geq C_j^{\min}$ held for all $t \in [t_j^{\text{achieve}}, T]$. Record any violation in `RunOutcome.preservation_violations`.

## 7.2 Development vs preservation phases

A capability that starts below the threshold is not in preservation violation — it has a **development obligation**. The framework separates three phases:

1. **Development feasibility.** Is the attainment target reachable given the learning rate and practice budget?
2. **Probabilistic attainment.** Is the probability of reaching the target at $t_j^{\text{achieve}}$ at least $1 - \epsilon_{\text{attain}}$?
3. **Subsequent preservation.** Once attained, does the capability stay above the threshold?

The daemon handles all three. When a capability is below threshold and $t < t_j^{\text{achieve}}$, the daemon estimates attainment probability. When the capability is above threshold and $t \geq t_j^{\text{achieve}}$, the daemon estimates preservation probability.

## 7.3 The receding horizon

The local preservation condition is:

$$\Pr_\pi(C_j(t') \geq C_j^{\min}, \forall t' \in [t, t+H_t]) \geq 1 - \epsilon_{\text{local}}$$

with $H_t = \min(H, T - t)$. The default $H = 50$ means the daemon checks the next 50 cycles.

The receding horizon trades off two things:

- **Longer horizon:** more predictive power, but more expensive to simulate and more sensitive to model error.
- **Shorter horizon:** cheaper, but less able to detect slow declines.

For most experiments, $H = 50$ is a reasonable default. Increase it if your dynamics have long time constants; decrease it if computational cost is the constraint.

## 7.4 The corrected Clopper–Pearson procedure

The certification rule uses the one-sided Clopper–Pearson lower confidence bound:

$$\underline{p}_{\text{pres}}(u; N_{\text{sim}}, \alpha_{\text{conf}}) \geq 1 - \epsilon_{\text{local}}$$

where $\underline{p}_{\text{pres}}$ is computed from $k$ successes out of $N_{\text{sim}}$ simulated trajectories:

$$\underline{p}_{\text{pres}} = \text{Beta}^{-1}(\alpha_{\text{conf}}; k, N_{\text{sim}} - k + 1)$$

**The critical value is the smallest $k$ whose lower bound meets the threshold.** It is **not** the largest — that would ordinarily be $N_{\text{sim}}$, requiring every trajectory to succeed.

For the default configuration:

```python
from pdap import clopper_pearson_lower, critical_value

N = 1000
p_min = 0.90
alpha = 0.05

k_star = critical_value(N, p_min, alpha)
print(f"k* = {k_star}")  # 889
print(f"lower bound at k* = {clopper_pearson_lower(k_star, N, alpha):.4f}")  # 0.9000
print(f"lower bound at N = {clopper_pearson_lower(N, N, alpha):.4f}")  # 0.9512
```

The correct critical value is 889, not 1000. The 889th success out of 1000 already establishes a 95% one-sided lower bound of 0.90. The prior formulation would have required all 1000 successes, which is both wrong and much more conservative than intended.

## 7.5 The power calculation

The sample size $N_{\text{sim}}$ is chosen to control the **certification power**: the probability that, when the true preservation probability exceeds the threshold by a practical margin $\Delta$, the lower bound will still meet the threshold.

```python
from pdap import certification_power, sample_size_for_power

p_min = 0.90
alpha = 0.05
delta = 0.02
beta = 0.10

N = sample_size_for_power(p_min, delta, alpha, beta)
print(f"N_sim = {N}")  # ~1063
print(f"Power at N = {certification_power(N, p_min + delta, p_min, alpha):.4f}")  # ~0.901
```

This is a **power** calculation, not a precision calculation. An earlier formulation in the manuscript used a precision criterion (lower bound exceeds $p_{\min} - \delta_{\text{stat}}$), which does not establish that the true probability exceeds $p_{\min}$. The power calculation does.

## 7.6 A worked example

Consider a preservation daemon with default configuration. The daemon's `certify` method takes an action, the current capability state, and a task sampler:

```python
from pdap import (
    DaemonConfig, DynamicsParams, PreservationDaemon, AssistanceAction, K,
)
import numpy as np

rng = np.random.default_rng(0)
daemon = PreservationDaemon(
    config=DaemonConfig(n_sim=None),  # power-calibrated ~1063
    dynamics=DynamicsParams(),
    rng=rng,
)

action = AssistanceAction((0.5,) * K, (0.5,) * K, (0.0,) * K)
C = np.array([0.7, 0.7, 0.7, 0.7, 0.7, 0.7])  # already above threshold
tau = np.zeros(K)
mandatory = {0}  # capability 0 is in the preservation set

def task_sampler(t):
    return np.ones(K, dtype=int), np.full(K, 0.5), np.full(K, 1/K), 0

result = daemon.certify(
    action=action, C=C, tau=tau, mandatory_set=mandatory,
    t=0, T=200, t_achieve={0: 0},  # already attained
    task_sampler=task_sampler, policy_rollout=lambda _c, _t: action,
)
print(result)
```

The result is a `CertificationResult` with fields `certified`, `reason`, `estimated_prob`, `lower_bound`, `n_sim`, `phase`.

## 7.7 Common mistakes

**Mistake 1: Using `n_sim=50` for certification.** With 50 trajectories, even perfect observation does not give a 95% lower bound of 0.90. The power-calibrated $N_{\text{sim}}$ is around 1063. Override `n_sim` only for fast CI or debugging.

**Mistake 2: Treating per-decision certification as system-wide.** Each decision gets its own 95% confidence bound. Across many decisions, the overall probability of at least one erroneous certification is larger than 5%. The library does not correct for this. If your research requires system-wide confidence, use a sequential procedure (e.g., confidence sequences); this is reserved for future work.

**Mistake 3: Assuming the daemon certifies the global constraint.** It does not. The global constraint is evaluated in post-hoc analysis. If `RunOutcome.preservation_violations > 0`, the global constraint was violated even if every local decision was certified.

**Mistake 4: Assuming the attainment-time placeholder is correct.** `PDAEnvironment._assign_attainment_times` uses `min(T, 50)` as a placeholder. For production runs, replace it with the iterative expected-state prediction in Appendix A.2 of the manuscript.

---

# Part 8: Running a complete experiment

## 8.1 The research question

This part walks through a complete experiment from design to report. The question is:

> **Does learning protection help when AI reliability is high?**

The intuition: if AI is very reliable, substitution produces excellent immediate performance, and the cost of learning protection (sacrificed performance) looks large. But learning protection may still be worth it if the goal is capability development — the performance cost of not substituting is small relative to the competence gain.

## 8.2 The experimental design

- **Factor 1: policy.** MA, PDA.
- **Factor 2: AI reliability.** `r_ai_mean` ∈ {0.70, 0.85, 0.95}.
- **Purpose scenario:** S1 (pure learning).
- **Horizon:** T = 200.
- **Seeds:** 100.
- **Outcomes:** cumulative performance, final competence, preservation violations.

This is a 2 × 3 factorial design with 100 replications. Total runs: 600.

## 8.3 The configuration

```python
import numpy as np
from pdap import RunConfig

POLICIES = ["MA", "PDA"]
RELIABILITIES = [0.70, 0.85, 0.95]
SEEDS = range(100)

def make_config(seed, policy, r_ai_mean):
    return RunConfig(
        seed=seed,
        policy_name=policy,
        env=dict(
            T=200, scenario="S1", r_ai_mean=r_ai_mean, w_crit=0.5,
        ),
        daemon=dict(n_sim=None),  # power-calibrated
        beam=dict(condition="A", evaluation_budget=5000),
    )
```

Note: the `RunConfig` dataclass expects sub-config objects, not dicts. The correct form:

```python
from pdap import (
    RunConfig, EnvConfig, DaemonConfig, BeamConfig,
)

def make_config(seed, policy, r_ai_mean):
    return RunConfig(
        seed=seed,
        policy_name=policy,
        env=EnvConfig(T=200, scenario="S1", r_ai_mean=r_ai_mean),
        daemon=DaemonConfig(n_sim=None),
        beam=BeamConfig(condition="A", evaluation_budget=5000),
    )
```

## 8.4 The execution

```python
from pdap import run_once

results = {}
for policy in POLICIES:
    for r_ai in RELIABILITIES:
        key = (policy, r_ai)
        results[key] = {"perf": [], "comp": [], "viol": []}
        for seed in SEEDS:
            cfg = make_config(seed, policy, r_ai)
            out = run_once(cfg)
            results[key]["perf"].append(out.cumulative_performance_expected)
            results[key]["comp"].append(out.mean_competence)
            results[key]["viol"].append(out.preservation_violations)
```

At default parameters, this takes roughly: 600 runs × (200 cycles × beam search + daemon simulation). The daemon simulation is the bottleneck. For a preliminary run, set `n_sim=100` and 10 seeds. For the full run, use `n_sim=None` and 100 seeds.

## 8.5 The analysis

Compute means, bootstrap confidence intervals, and the performance-competence trade-off:

```python
from pdap import bootstrap_ci
import numpy as np

print(f"{'policy':6s}  {'r_ai':5s}  {'perf':>15s}  {'comp':>12s}  {'viol':>6s}")
for policy in POLICIES:
    for r_ai in RELIABILITIES:
        key = (policy, r_ai)
        perf = np.array(results[key]["perf"])
        comp = np.array(results[key]["comp"])
        viol = np.array(results[key]["viol"])
        perf_ci = bootstrap_ci(perf)
        comp_ci = bootstrap_ci(comp)
        print(f"{policy:6s}  {r_ai:5.2f}  "
              f"{perf.mean():.2f} [{perf_ci[0]:.2f}, {perf_ci[1]:.2f}]  "
              f"{comp.mean():.3f} [{comp_ci[0]:.3f}, {comp_ci[1]:.3f}]  "
              f"{viol.mean():.1f}")
```

The key quantities are the **performance cost of PDA** and the **competence cost of MA**, at each reliability level:

```python
for r_ai in RELIABILITIES:
    ma_perf = np.mean(results[("MA", r_ai)]["perf"])
    pda_perf = np.mean(results[("PDA", r_ai)]["perf"])
    ma_comp = np.mean(results[("MA", r_ai)]["comp"])
    pda_comp = np.mean(results[("PDA", r_ai)]["comp"])
    print(f"r_ai={r_ai:.2f}: "
          f"perf cost of PDA = {ma_perf - pda_perf:+.2f}, "
          f"competence benefit = {pda_comp - ma_comp:+.3f}")
```

## 8.6 The report

Structure the report around four claims:

1. **PDA sacrifices immediate performance.** Report the performance cost of PDA at each reliability level. Expect the cost to be largest at high reliability (where MA's advantage is largest).

2. **PDA preserves competence.** Report the final competence of MA vs. PDA. Expect MA to have low competence (deskilling pathway) and PDA to have higher competence.

3. **The trade-off is larger when AI is more reliable.** This is the interesting finding: high AI reliability makes substitution look more attractive, but the learning cost of substitution is larger — not smaller — because the learner is more likely to accept the AI output.

4. **The trade-off is not absolute.** Report cases where MA performs well enough and PDA's cost is high enough that MA is defensible. Identify those cases explicitly.

A template report:

> *In a 2×3 factorial study (policy × AI reliability, N=100 seeds per cell), we found that maximum automation (MA) achieved cumulative performance of X.X, compared with X.X for purpose-dependent assistance (PDA), a cost of X.X performance units. However, PDA achieved final competence of 0.XX, compared with 0.XX for MA, a competence benefit of 0.XX. The performance cost of PDA grew from X.X at r_ai=0.70 to X.X at r_ai=0.95, while the competence benefit also grew from 0.XX to 0.XX — the trade-off is largest when AI is most reliable. Bootstrap 95% confidence intervals are reported in Table 1. Full code and random seeds are available at [repository].*

---

# Part 9: Extending the framework

## 9.1 Adding a capability dimension

The library uses $K = 6$ capability dimensions (declarative knowledge, procedural skill, perceptual discrimination, metacognitive monitoring, supervisory oversight, creative generation). To add a seventh:

1. Modify `pdap/core.py` to add the dimension to `CAPABILITY_NAMES` and $K$.
2. Update `LEARNING_OUTCOME_MATRIX` to have shape $(|\mathcal{L}|, 7)$.
3. Update `DynamicsParams` to have `alpha`, `beta`, `chi` of length 7.
4. Update any hardcoded dimension-specific logic (e.g., `acquisition_targets`).

This is a substantial change and should be done as a fork, not a monkey-patch. An example:

```python
# In a fork of pdap/core.py
CAPABILITY_NAMES = (
    "declarative_knowledge", "procedural_skill",
    "perceptual_discrimination", "metacognitive_monitoring",
    "supervisory_oversight", "creative_generation",
    "ethical_reasoning",  # new
)
K = len(CAPABILITY_NAMES)  # 7
```

Then update `LEARNING_OUTCOME_MATRIX` in `predicates.py` to have 7 columns. Whether ethical reasoning is *targeted by* algorithm design (column 6, row 0) is a domain question: the answer depends on your learning outcome's definition. Do not assume yes by default.

## 9.2 Adding a learning outcome

To add a learning outcome, extend `LEARNING_OUTCOMES` and add a row to `LEARNING_OUTCOME_MATRIX`:

```python
LEARNING_OUTCOMES = (
    "algorithm_design", "procedural_implementation",
    "perceptual_diagnosis", "creative_composition",
    "debugging",  # new
)

LEARNING_OUTCOME_MATRIX = np.array([
    [1, 0, 0, 1, 0, 1],  # algorithm_design
    [0, 1, 0, 1, 0, 0],  # procedural_implementation
    [1, 0, 1, 1, 0, 0],  # perceptual_diagnosis
    [0, 0, 0, 1, 0, 1],  # creative_composition
    [0, 1, 0, 1, 0, 0],  # debugging: procedural skill and metacognition
])
```

Justify each entry: for debugging, procedural skill is targeted (you need to read and modify code) and metacognitive monitoring is targeted (you need to check your assumptions), but declarative knowledge, perceptual discrimination, and creative generation are not. Update the task-generation code to sample the new outcome.

## 9.3 Adding a purpose scenario

To add a scenario, extend `PURPOSE_SCENARIOS`:

```python
PURPOSE_SCENARIOS = {
    # ... existing scenarios ...
    "S6": lambda t, T: Purpose(0.6, 0.3, 0.1),  # learning-dominant mixed
    "S7": lambda t, T: (
        Purpose(0.7, 0.2, 0.1) if t < T // 3
        else Purpose(0.3, 0.5, 0.2) if t < 2 * T // 3
        else Purpose(0.1, 0.7, 0.2)
    ),  # two-stage purpose shift
}
```

S7 is a more realistic purpose trajectory: a learning activity that gradually becomes a performance activity as competence grows. This is a good test of whether PDA responds appropriately to gradual purpose shifts.

## 9.4 Writing a custom policy

All policies subclass `Policy` and implement `select(ctx, beam)`. To write a curriculum-aware policy:

```python
from pdap import AssistanceAction, K, Policy

class CurriculumAware(Policy):
    """Start with maximum guidance, fade as competence grows."""
    name = "CA"

    def select(self, ctx, beam):
        required = np.where(ctx.task.required == 1)[0]
        # Fade guidance based on current competence
        mean_comp = ctx.estimate[required].mean()
        g_level = 1.0 if mean_comp < 0.5 else 0.5 if mean_comp < 0.75 else 0.0
        s = np.zeros(K)
        g = np.zeros(K)
        o = np.zeros(K)
        for k in required:
            g[k] = g_level
            o[k] = 0.5 if g_level > 0 else 0.0
        return AssistanceAction(tuple(s), tuple(g), tuple(o))
```

To use it, register it with `build_policy` (or monkey-patch):

```python
import pdap.runner as runner

def build_policy(name, daemon):
    if name == "CA":
        return CurriculumAware()
    # ... existing cases ...
    return runner.build_policy(name, daemon)

runner.build_policy = build_policy
cfg.policy_name = "CA"
```

## 9.5 Adding a task type

Task generation is in `pdap/tasks.py`. To add a new task type (say, tasks that require a specific pair of capabilities rather than a random subset), override `generate_task`:

```python
import pdap.tasks as tasks
import numpy as np

def generate_pairwise_task(cfg, rng, outcome_idx=None):
    # Always require capabilities 0 and 1 together
    q = np.zeros(tasks.K, dtype=int)
    q[[0, 1]] = 1
    w = np.zeros(tasks.K)
    w[[0, 1]] = 0.5
    e = np.zeros(tasks.K)
    e[[0, 1]] = 0.5
    return tasks.TaskSpec(q, w, e, outcome_idx or 0)

tasks.generate_task = generate_pairwise_task
```

This is a monkey-patch. For publication, fork the library.

## 9.6 Modifying the dynamics

To modify the capability dynamics, subclass `DynamicsParams` or override the transition functions:

```python
import pdap.dynamics as dyn

def criticality_weighted_forgetting(C, tau, params):
    # Forgetting is 2x faster for capabilities in the preservation set
    base = params.lambda_forget * C * (1 - np.exp(-tau / params.tau_0))
    # Requires passing criticality; this is illustrative
    return base

dyn.forgetting = criticality_weighted_forgetting
```

This is a placeholder: the real implementation requires threading criticality through the transition. For research that requires this, fork the library and modify `transition` accordingly.

---

# Part 10: Common pitfalls

## 10.1 Treating PDA as optimal

PDA is a **constrained model-predictive (myopic) policy**. It optimizes the one-step objective subject to constraints. It is not an optimal finite-horizon planner. Differences between PDA and a true optimal policy reflect both the value of constraints and the cost of the myopic approximation.

When you report PDA's performance, state this explicitly. Do not write "PDA is optimal subject to the constraints" — it is not.

## 10.2 Conflating verification and effectiveness

The framework separates two questions:

- **Verification:** does the constraint machinery work?
- **Effectiveness:** does the policy produce useful outcomes?

The `RunOutcome` fields are separate, but it is easy to blur them in prose. Do not write "PDA reduced preservation violations by X" as if this were an empirical finding. It is partly a definitional consequence of PDA's constraint enforcement. The interesting empirical question is the *cost* at which the reduction was achieved.

## 10.3 Using N_sim=50 for certification

Already covered in Part 7.7. The 50-trajectory sample is insufficient for a 95% lower bound of 0.90. Use the power-calibrated value (`n_sim=None`) for publication.

## 10.4 Assuming flourishing is measured

The library computes competence, autonomy, engagement, and performance. These are Level-2 developmental proxies. They are not flourishing. Flourishing requires long-term well-being, meaning, relationships, and quality of life — none of which the simulation measures.

When you write about your results, do not say "PDA improves flourishing." Say "PDA improves competence and practice outcomes, which are relevant to flourishing, but the effect on flourishing itself is not measured."

## 10.5 Assuming the beam search finds optima

The beam search is a heuristic. It is *verified* to match exhaustive enumeration on $K \leq 2$ instances, but it is not guaranteed to find global optima at scale. For Condition B (search-stabilized), report the optimality gap on small instances to bound the search error.

When you report Condition B results, write "search-stabilized" rather than "converged." Stabilization is not optimality.

## 10.6 Forgetting the attainment-time placeholder

`PDAEnvironment._assign_attainment_times` uses `min(T, 50)` as a placeholder. For production runs, replace it with the iterative algorithm in Appendix A.2:

```python
def iterative_attainment_time(C_0, alpha, h_bar, g_bar, m_bar, lambda_f, tau_bar, tau_0, C_min, T):
    """Appendix A.2 iterative attainment-time prediction."""
    C = C_0
    for t in range(T):
        G = (1 - C) * (alpha * h_bar + beta * g_bar * m_bar)
        D = lambda_f * C * (1 - np.exp(-tau_bar / tau_0))
        C = np.clip(C + G - D, 0, 1)
        if C >= C_min + delta:
            return t + 1
    return None  # infeasible
```

Without this, the development phase of the daemon is not exercised as specified.

## 10.7 Over-interpreting small-effect differences

With 100 seeds, small differences between policies may be statistically significant but practically meaningless. Report both: effect size and confidence interval. A difference of 0.005 in mean competence across 100 seeds may have a tight CI but no research significance.

Set a minimum effect size threshold before running the experiment. For example: "We will only report a difference as substantive if it exceeds 0.05 in competence or 0.5 in cumulative performance." This protects against over-interpreting noise.

---

# Part 11: Reporting your results

## 11.1 What to report

For a computational study using the framework, report:

- **Configuration.** All `RunConfig` fields: scenario, `T`, `r_ai_mean`, `w_crit`, beam condition and budget, daemon `n_sim`, dynamics parameters, seed count.
- **Verification results.** The `RunOutcome` verification fields, at least the mean `constraint_verification_agreement`. If you ran Stage-1 beam-vs-exhaustive, report the match rate.
- **Effectiveness results.** For each policy: mean and 95% bootstrap CI of `cumulative_performance_expected`, `mean_competence`, `preservation_violations`. If you ran the PAO–PDA decomposition, report both components.
- **Sensitivity results.** Direction of findings across parameter sweeps (learning rate, forgetting rate, AI reliability, engagement model).
- **Reproducibility information.** Repository URL, commit hash, random seeds, Python version, package versions (use `pip freeze > requirements-lock.txt`).

## 11.2 How to report

Present results in a table:

| Policy | Perf (mean [CI]) | Comp (mean [CI]) | Viol (mean [CI]) | Cost |
|---|---|---|---|---|
| MA | 18.23 [17.91, 18.55] | 0.521 [0.498, 0.544] | 12.3 [11.1, 13.5] | 0.723 |
| LP | 15.68 [15.40, 15.96] | 0.698 [0.675, 0.721] | 2.1 [1.4, 2.8] | 0.312 |
| PAO | 16.12 [15.81, 16.43] | 0.654 [0.631, 0.677] | 5.7 [4.9, 6.5] | 0.398 |
| PDA | 16.89 [16.60, 17.18] | 0.712 [0.689, 0.735] | 0.3 [0.1, 0.5] | 0.345 |
| UAPO | 18.20 [17.88, 18.52] | 0.518 [0.495, 0.541] | 12.1 [10.9, 13.3] | 0.731 |

Include a separate table for sensitivity results and a separate table for PAO–PDA decomposition. Do not merge them into one giant table.

## 11.3 A template

> *We ran a five-policy comparison under pure learning (S1, T=200, N=100 seeds). Table 1 reports mean and bootstrap 95% CI for cumulative performance, final competence, preservation violations, and mean assistance cost.*
>
> *MA and UAPO achieved the highest cumulative performance (18.2) but the lowest final competence (0.52). PDA achieved substantially higher competence (0.71) at a performance cost of 1.3 units. The performance-competence trade-off is visible in the Pareto frontier (Figure 1).*
>
> *The PAO–PDA decomposition (Table 2) attributes 0.62 of the 0.77 performance gap to constraint enforcement (PDA's constraints reject the PAO optimum) and 0.15 to search approximation. The constraint-attributable component is the framework's intended effect; the approximation component is bounded by the Stage-1 verification (match rate 1.00 on K=2 instances).*
>
> *Sensitivity analysis (Table 3) shows the direction of findings is robust to learning rate (0.10–0.30), forgetting rate (0.01–0.10), and engagement model (A vs. B). The magnitude of the trade-off varies by ±0.2 in competence.*
>
> *All code, seeds, and configuration files are available at [repository URL].*

---

# Part 12: What comes next

## 12.1 Stage-2/3/4 experiments

The Stage-1 verification (Part 2.5) establishes that the machinery works. The full test of the framework's hypotheses requires:

- **Stage 2:** small stochastic simulation ($K=3$, $T=50$) to debug and validate before scaling.
- **Stage 3:** full simulation ($K=6$, $T \in \{50, 200, 1000\}$, full sensitivity range) to test H1–H6.
- **Stage 4:** end-to-end daemon certification rates at scale.

If your research contributes a Stage-3 or Stage-4 result, it makes a substantial contribution to the framework's empirical evaluation. Design your study to fill the gaps.

## 12.2 Human-subjects validation

The framework's computational claims are validated by simulation. The framework's *psychological* claims — that substitution reduces practice, that guidance engages metacognition, that learners master and retain at the predicted rates — require human-subjects validation.

A natural experiment: recruit learners who use AI assistance under different policies (MA, LP, PDA), measure their performance and competence at each stage, and test whether the predicted patterns appear. The Stage-1 verification confirms the machinery works; the human-subjects study confirms the machinery is calibrated to human learning.

## 12.3 Extending the theory

The framework has open theoretical questions:

- **Purpose conflict resolution.** When purposes conflict within a single episode (e.g., an emergency where a student is learning and a patient is at risk), how should priority be determined? The current framework defers to hard safety constraints, but the boundary between "hard safety" and "purpose weight" is not always sharp.
- **Emergent purpose detection.** The framework distinguishes declared, inferred, and emergent purposes. Detection of emergent purposes — a learner who starts with a performance goal and gradually develops a learning goal — is not implemented.
- **Multiple agents.** The framework models a single human and a single AI. Multi-agent configurations (teams of humans and AIs) raise additional issues.
- **Cross-domain generalization.** The framework is specified abstractly, but its calibration to specific domains (education, medicine, programming) requires domain-specific parameter estimation.

If your research addresses one of these, it makes a theoretical contribution to the framework, not just an empirical one.

## 12.4 Contributing to the library

The library is a shared resource. Contributions are welcome:

- **Bug fixes.** Report via GitHub issue with a minimal reproduction.
- **New policies.** Fork, implement, add a test, open a pull request. New policies should be motivated by a specific research question, not by novelty for its own sake.
- **New domain configurations.** If you calibrate the framework to a new domain (a new learning-outcome matrix, a new capability-dimension set), consider contributing the calibrated configuration back to the library. It saves other researchers the calibration work.
- **Corrections to the manuscript.** If you find a discrepancy between the library and the manuscript, report it. The manuscript should be corrected, not the library, unless the library's behavior is a deliberate implementation choice.

---

# Appendix A: Glossary

- **A_L**: Learning-purpose activation predicate. Returns 1 if learning outcome ℓ is currently governing the activity, 0 otherwise.
- **Capability state**: The vector $\mathbf{C}_t \in [0,1]^K$ of human competence levels. Distinct from relevance $\mathbf{R}_t$ and criticality $\mathbf{K}_t$.
- **COH**: Constrained Object Hierarchy. A formal framework for representing intelligent systems as hierarchical compositions subject to multi-domain constraints.
- **E**: Essential-learning predicate. Returns 1 if action $a$ substitutes for an essential learning process.
- **k\***: The critical value in the Clopper–Pearson procedure. The smallest integer $k$ whose lower bound exceeds the threshold.
- **L_ℓk**: Learning-outcome matrix entry. 1 if capability $k$ is targeted by outcome ℓ, 0 otherwise.
- **MA**: Maximum Automation. Substitute as much as possible.
- **N_sim**: Number of simulated trajectories in the daemon's certification procedure. Power-calibrated to ~1063 by default.
- **PAO**: Purpose-Aware Optimization. Optimize purpose-weighted objective without COH constraints.
- **PDA**: Purpose-Dependent Assistance. The framework's proposed policy.
- **PDAP**: Purpose-Dependent Assistance Principle. The framework's central theoretical claim.
- **Purpose vector**: The triple $(p_L, p_P, p_I)$ of learning, performance, and intrinsic-participation weights, summing to 1.
- **S1–S5**: Pre-registered purpose scenarios. S1 is pure learning; S2 is pure performance; S3 is mixed; S4 is mixed with intrinsic; S5 is purpose shift.
- **UAPO**: Unconstrained Adaptive Performance Optimization. Maximize performance without purpose awareness.

# Appendix B: Further reading

- The manuscript for the full theoretical development.
- The reference implementation at `github.com/hongxueharriswang/pdap-lib`.
- The foundational COH paper (Wang, 2025) for the formal nine-tuple.
- The education-for-flourishing paper (Wang, 2026) for the broader flourishing framework.
- The SYNC framework (Fan et al., 2026) for the metacognitive engagement model.
- The endoscopy study (Budzyń et al., 2025) for the deskilling evidence.
- The persistence RCTs (Liu et al., 2026) for the causal evidence.
- The knowledge-collapse model (Acemoglu, Kong & Ozdaglar, 2026) for the collective dimension.

---

*This tutorial is a living document. If you find an error, an ambiguity, or an example that does not run, please open an issue at `github.com/hongxueharriswang/pdap-lib`.*