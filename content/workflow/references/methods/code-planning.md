# I6 · Plan

1. **Decompose** into small tasks (≤ 30–60 min each).
2. **Order** tasks by dependencies and risk (do the riskiest first).
3. **Define checkpoints** with concrete “pass/fail” criteria.
4. **Plan artifacts**: where code, data, plots, and reports will be written.
5. **Plan Academic Analysis Code evidence**: dataset lineage checks, model diagnostics, robustness checks, manuscript-facing tables/figures, and rerun evidence.
6. **Plan commands**: exact commands to run for each checkpoint.

## Required plan format (`code/plan.md`)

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
