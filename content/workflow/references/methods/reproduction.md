# Verify computational claims

## I4 · Reproduce results

Create or update `RESEARCH/[topic]/quality-gate-report.md` with a Q4 `semantic_checks` entry using `q4_reproducibility_baseline`. Use structured evidence refs for the semantic check: each `evidence_refs` item must include `artifact`, `anchor`, and `supports`, with optional `claim_id` or `diagnostic_id` when the evidence maps to a specific claim or diagnostic. Evidence must point to data lineage, code entrypoints, environment files, command logs, seeds, outputs, and rerun limits. If a reported result cannot be traced to an input, script, command, or output artifact, set Q4 to `BLOCKED` and record the missing reproducibility baseline as a blocking issue.

- **Environment**: language versions + key dependencies pinned
- **Randomness**: seeds controlled; nondeterminism documented
- **Data provenance**: where data came from; hashes/versions when possible
- **Execution**: one-command rerun path (or a short ordered list)
- **Outputs**: paths are stable and documented

## Required audit format (`code/reproducibility_audit.md`)

````markdown
---
task_id: I4
template_type: reproducibility_audit
topic: <topic>
primary_artifact: code/reproducibility_audit.md
---

# Reproducibility Audit

## Audit Contract Block
```json
{
  "task_id": "I4",
  "topic": "<topic>",
  "audit_artifact": "code/reproducibility_audit.md",
  "reviewed_artifacts": ["code/plan.md", "code/performance_profile.md"],
  "environment_files": ["requirements.txt"],
  "seed_policy_status": "PASS | WARN | BLOCK",
  "rerun_entrypoints": [
    {"command": "..."}
  ],
  "verdict": "PASS | WARN | BLOCK",
  "blocking_gaps": ["..."]
}
```

## Audit Scope
- ...

## Environment Evidence
- ...

## Data Provenance / Immutability
- ...

## Determinism / Seed Control
- ...

## Rerun Recipe
1. ...

## Failure Points / Recovery
- ...

## Audit Verdict
- ...

## Required Remediations
- ...

## Confidence
- 0.xx
````

### Formal outputs

- `ReproducibilityReport`: write `RESEARCH/[topic]/code/reproducibility_audit.md`.
