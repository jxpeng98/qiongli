# Specify, plan or execute analysis code

Read only the section for the requested artifact. Use the agreed estimand,
dataset lineage, sample definition and diagnostics. Keep planned checks
distinct from observed execution evidence.

## I5 · Specify

1. **Define success criteria**: what counts as “correct” (and what doesn’t).
2. **Specify I/O contracts**:
   - input files/columns/shapes
   - output artifacts (paths + formats)
3. **Lock Academic Analysis Code context**:
   - estimand or target claim
   - analysis_plan_source
   - dataset lineage and sample construction
   - manuscript_outputs for tables, figures, and result files
   - model diagnostics and robustness_checks
4. **List invariants**: properties that must always hold (e.g., probability sums to 1).
5. **Enumerate edge cases**: missing data, empty groups, small-k meta-analysis, non-convergence.
6. **Allowed dependencies**: language + libraries + version constraints.
7. **Determinism rules**: seeds, randomness sources, hardware nondeterminism notes.
8. **Validation plan**:
   - synthetic data checks
   - unit tests for core functions
   - regression tests for known examples

### Required spec format (`code/code_specification.md`)

````markdown
---
task_id: I5
template_type: code_specification
topic: <topic>
primary_artifact: code/code_specification.md
---

# Code Specification

## Spec Contract Block
```json
{
  "task_id": "I5",
  "topic": "<topic>",
  "method_or_pipeline": "<name>",
  "primary_artifact": "code/code_specification.md",
  "estimand": "<estimand-or-target-claim>",
  "analysis_plan_source": "<path-or-summary>",
  "inputs": [
    {"path": "...", "schema": "..."}
  ],
  "outputs": [
    {"path": "...", "format": "..."}
  ],
  "dataset_lineage": {
    "raw_inputs": ["..."],
    "cleaning_rules": ["..."],
    "exclusions": ["..."],
    "derived_variables": ["..."],
    "sample_construction": "..."
  },
  "manuscript_outputs": [
    {"path": "manuscript/tables/...", "supports_claim": "..."}
  ],
  "diagnostics": ["..."],
  "robustness_checks": ["..."],
  "dependencies": {
    "python": ["package>=version"]
  },
  "seeds_policy": {
    "global_seed": "...",
    "nondeterminism_notes": "..."
  },
  "acceptance_tests": [
    {"name": "...", "metric": "...", "pass_condition": "..."}
  ],
  "blocked_decisions": ["..."]
}
```

## Goal
- ...

## Non-Goals
- ...

## Inputs (Schema)
- ...

## Outputs (Paths)
- ...

## Academic Analysis Code
- Estimand / target claim:
- Analysis plan source:
- Dataset lineage:
- Manuscript-facing outputs:
- Model diagnostics:
- Robustness checks:
- Disallowed engineering scaffolding: service layers, controllers, framework scaffolds, and unnecessary classes unless explicitly justified.

## Functional Requirements
1. ...

## Non-Functional Requirements
- Performance:
- Determinism:
- Logging:

## Edge Cases And Failure Modes
- ...

## Validation Matrix
| Check | Metric / Observable | Pass Condition | Artifact |
| --- | --- | --- | --- |
| ... | ... | ... | ... |

## Disallowed Shortcuts
- ...

## Blocked Decisions / Escalations
- ...
````

### Formal outputs

- `CodeSpec`: write `RESEARCH/[topic]/code/code_specification.md`.

## I6 · Plan

1. **Decompose** into small tasks (≤ 30–60 min each).
2. **Order** tasks by dependencies and risk (do the riskiest first).
3. **Define checkpoints** with concrete “pass/fail” criteria.
4. **Plan artifacts**: where code, data, plots, and reports will be written.
5. **Plan Academic Analysis Code evidence**: dataset lineage checks, model diagnostics, robustness checks, manuscript-facing tables/figures, and rerun evidence.
6. **Plan commands**: exact commands to run for each checkpoint.

### Required plan format (`code/plan.md`)

````markdown
---
task_id: I6
template_type: code_plan
topic: <topic>
primary_artifact: code/plan.md
---

# Execution Plan

## Plan Contract Block
```json
{
  "task_id": "I6",
  "topic": "<topic>",
  "spec_source": "code/code_specification.md",
  "plan_artifact": "code/plan.md",
  "steps": [
    {
      "step_id": "S1",
      "depends_on": [],
      "owner": "<agent-or-role>",
      "command": "<exact command>",
      "outputs": ["..."],
      "checkpoint": "<observable pass/fail rule>",
      "rollback": "<recovery action>"
    }
  ],
  "dataset_lineage_checks": ["..."],
  "diagnostics": ["..."],
  "robustness_checks": ["..."],
  "manuscript_outputs": ["..."],
  "rerun_evidence": ["..."]
}
```

## Scope Lock
- ...

## Assumptions From Spec
- ...

## Step Ledger
1. [ ] `S1` — owner — output — checkpoint — rollback

## Checkpoint Matrix
| Step | Inputs | Output | Pass Condition | Failure Trigger |
| --- | --- | --- | --- | --- |
| ... | ... | ... | ... | ... |

## Academic Analysis Code Evidence Plan
- Dataset lineage checks:
- Model diagnostics:
- Robustness checks:
- Manuscript-facing outputs:
- Rerun evidence:
- Anti-pattern guard: avoid service layers, controllers, framework scaffolding, and unnecessary classes unless the specification explicitly justifies them.

## Exact Run Commands
- ...

## Parallelization / Dependency Map
- ...

## Rollback / Recovery
- ...

## Risks / Blockers
- ...
````

### Formal outputs

- `CodePlan`: write `RESEARCH/[topic]/code/plan.md`.

## I7 · Execute and record evidence

1. **Implement incrementally** with tests after each unit.
2. **Validate** against the spec (I/O, invariants, edge cases).
3. **Add a minimal runnable entrypoint** (script or CLI).
4. For performance work or formal I7, **profile** hot paths (time and memory) and record results.
5. **Document** how to reproduce:
   - dependencies
   - commands
   - expected outputs

### Required performance profile format (`code/performance_profile.md`)

````markdown
---
task_id: I7
template_type: performance_profile
topic: <topic>
primary_artifact: code/performance_profile.md
---

# Performance Profile

## Execution Contract Block
```json
{
  "task_id": "I7",
  "topic": "<topic>",
  "plan_source": "code/plan.md",
  "performance_artifact": "code/performance_profile.md",
  "analysis_outputs": ["analysis/..."],
  "documentation_outputs": ["code/documentation/..."],
  "container_outputs": ["code/container_config/..."],
  "validation_runs": [
    {"step_id": "S1", "evidence": "..."}
  ],
  "profiling_targets": [
    {"component": "...", "command": "..."}
  ]
}
```

## Scope Executed
- ...

## Implementation Ledger
| Step ID | Planned Output | Observed Output | Status | Notes |
| --- | --- | --- | --- | --- |
| S1 | ... | ... | PASS | ... |

## Validation Evidence
| Check | Evidence | Result | Artifact |
| --- | --- | --- | --- |
| ... | ... | ... | ... |

## Artifact Inventory
- `analysis/...`
- `code/documentation/...`
- `code/container_config/...`

## Environment / Containerization
- OS:
- Python/R version:
- Key deps:

## Profiling Results
- Dataset size:
- Command:
| Component | Time | Notes |
|---|---:|---|

## Optimization Actions Taken
1. ...

## Reproduction Commands
1. ...

## Remaining Gaps / Blockers
- ...
````

### Formal outputs

- `PerformanceProfile`: write `RESEARCH/[topic]/code/performance_profile.md`.
