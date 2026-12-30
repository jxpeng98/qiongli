# I8 · Review code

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

## Domain Profile Review Contract

Do not maintain local domain review checklists in this skill. For each detected method, load `skills/domain-profiles/[domain].yaml`, match against `method_templates[*]`, and review implementation, outputs, and reports against the template's `required_diagnostics`, `required_artifacts`, `failure_modes`, and `minimum_report_fields`. If the method is absent from the profile, record an insufficient-input or unsupported-method finding rather than inventing domain rules.

## Required review format (`code/code_review.md`)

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
