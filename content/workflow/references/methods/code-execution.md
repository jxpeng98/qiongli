# I7 · Execute and record evidence

1. **Implement incrementally** with tests after each unit.
2. **Validate** against the spec (I/O, invariants, edge cases).
3. **Add a minimal runnable entrypoint** (script or CLI).
4. **Profile** hot paths (time + memory) and record results.
5. **Document** how to reproduce:
   - dependencies
   - commands
   - expected outputs

## Required performance profile format (`code/performance_profile.md`)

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
