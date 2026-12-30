# I5 · Specify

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

## Required spec format (`code/code_specification.md`)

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
