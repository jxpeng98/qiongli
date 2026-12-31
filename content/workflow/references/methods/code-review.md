# Reproduction audit or code review

Select I4 for independent rerun evidence or I8 for implementation quality.
Reviewing a script alone cannot establish that it reproduces a result.

## I4 · Reproduce results

Create or update `RESEARCH/[topic]/quality-gate-report.md` with a Q4 `semantic_checks` entry using `q4_reproducibility_baseline`. Use structured evidence refs for the semantic check: each `evidence_refs` item must include `artifact`, `anchor`, and `supports`, with optional `claim_id` or `diagnostic_id` when the evidence maps to a specific claim or diagnostic. Evidence must point to data lineage, code entrypoints, environment files, command logs, seeds, outputs, and rerun limits. If a reported result cannot be traced to an input, script, command, or output artifact, set Q4 to `BLOCKED` and record the missing reproducibility baseline as a blocking issue.

- **Environment**: language versions + key dependencies pinned
- **Randomness**: seeds controlled; nondeterminism documented
- **Data provenance**: where data came from; hashes/versions when possible
- **Execution**: one-command rerun path (or a short ordered list)
- **Outputs**: paths are stable and documented

### Required audit format (`code/reproducibility_audit.md`)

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

## I8 · Review code

### Gate-Aware Review

Review code and analysis outputs against `standards/quality-gate-contract.yaml`. For domain methods, load `skills/domain-profiles/[domain].yaml` and compare the implementation to `method_templates[*].required_diagnostics`, `failure_modes`, and `minimum_report_fields`; block when reported estimates omit required fields or diagnostics.

### Correctness
- Does the implementation match the method/spec (I5)?
- Are edge cases handled explicitly?
- Are there silent failure modes (NaNs, empty slices, wrong joins)?
- Do loops/vectorizations match mathematical definitions exactly?

### Statistical validity
- Are estimands and standard errors computed correctly?
- Are assumptions checked (or at least flagged)?
- Are multiple comparisons / leakage risks addressed (if relevant)?
- Is the effect size reported alongside p-values?

### Reproducibility
- Fixed seeds where appropriate
- Deterministic pipelines documented (versions, configs)
- Clear rerun instructions in `code/documentation/`
- Container config (Docker/Singularity) if applicable

### Security / data safety (as applicable)
- No secrets in code
- Safe file I/O paths
- Privacy constraints respected (D3)

### Domain Profile Review Contract

Do not maintain local domain review checklists in this skill. For each detected method, load `skills/domain-profiles/[domain].yaml`, match against `method_templates[*]`, and review implementation, outputs, and reports against the template's `required_diagnostics`, `required_artifacts`, `failure_modes`, and `minimum_report_fields`. If the method is absent from the profile, record an insufficient-input or unsupported-method finding rather than inventing domain rules.

### Required review format (`code/code_review.md`)

````markdown
---
task_id: I8
template_type: code_review
topic: <topic>
primary_artifact: code/code_review.md
---

# Code Review

## Review Contract Block
```json
{
  "task_id": "I8",
  "topic": "<topic>",
  "review_target": "<code / notebook / pipeline>",
  "spec_source": "code/code_specification.md",
  "plan_source": "code/plan.md",
  "review_artifact": "code/code_review.md",
  "verdict": "PASS | BLOCK",
  "blocking_findings": [
    {"finding_id": "P1-01"}
  ],
  "review_coverage": [
    "method_fidelity",
    "statistical_validity",
    "reproducibility"
  ]
}
```

## Verdict
- ...

## Scope Reviewed
- ...

## Findings Table
| Finding ID | Severity | Area | Evidence | Required Action |
| --- | --- | --- | --- | --- |
| P1-01 | P1 | statistical_validity | ... | ... |

## Blocking Findings
1. ...

## Non-Blocking Findings
- ...

## Domain Checklist Status
- [ ] Item 1 (from domain profile)
- [ ] Item 2
- ...

## Reproducibility / Statistical Validity
- ...

## Required Fix Order
1. ...

## Residual Risks
- ...

## Confidence
- 0.xx
````

### Formal outputs

- `CodeReview`: write `RESEARCH/[topic]/code/code_review.md`.
