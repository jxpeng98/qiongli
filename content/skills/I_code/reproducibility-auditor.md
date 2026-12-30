---
id: reproducibility-auditor
stage: I_code
description: "Audit a computational result, inspect research code or prepare a reproducible handoff."
inputs:
  - type: AnalysisCode
outputs:
  - type: ReproducibilityReport
    artifact: "code/reproducibility_audit.md"
tools: [filesystem]
tags: [code, reproducibility, audit, random-seeds, containerization]
domain_aware: false
---

# Review code and reproduce results

## Purpose

Audit a computational result, inspect research code or prepare a reproducible handoff.

## When to Use

- I4 · Verify that the reported results can be reproduced → `references/methods/reproduction.md`.
- I8 · Review code for numerical validity, logic and traceability → `references/methods/code-review.md`.
- I9 · Assemble a releasable subset with documented omissions and reuse terms → `references/methods/release.md`.

## Inputs

Use the declared entry point, source and input versions, target tables, environment and permitted distribution scope.

## Process

Distinguish static review, a successful run and agreement with the cited result. Check reproducibility in isolation only when execution is authorized.

For formal Q4, use `standards/quality-gate-contract.yaml`. Record `q4_reproducibility_baseline` in `quality-gate-report.md` under `semantic_checks`. Anchor the reproducibility baseline with structured evidence. Each `evidence_refs` item needs `artifact`, `anchor` and `supports`. Missing required evidence blocks the gate.

## Output Contract

Report what ran, divergence from expected results and blockers. For a release, inventory inclusions and exclusions.
For formal outputs follow the selected row in `references/task-routes.md`.

## Quality Bar

Report the compared version, observed differences, unresolved dependencies and license or data restrictions.
Apply `references/academic-output-rubric.md`.

## Common Pitfalls

Do not publish restricted inputs, secrets or a release. A reviewer role alone does not prove independent execution.
