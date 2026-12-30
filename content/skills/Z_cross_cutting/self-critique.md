---
id: self-critique
stage: Z_cross_cutting
description: "Test a claim, draft or completed analysis against its sources and applicable review criteria."
inputs:
  - type: AnyArtifact
outputs:
  - type: CritiqueLog
    artifact: "review/self_critique_log.md"
tools: [filesystem]
tags: [cross-cutting, critique, red-team, quality-assurance, Socratic]
domain_aware: false
---

# Check evidence and claims

## Purpose

Test a claim, draft or completed analysis against its sources and applicable review criteria.

## When to Use

- Compare a passage with original sources → Verify a claim in `references/evidence-ledger-contract.md`.
- Review defects, verify corrections or track formal passes → `references/methods/claim-review.md`.

## Inputs

Use the requested scope, source versions, candidate artifact, protocol and prior findings.

## Process

Inspect the consequential claim first. Distinguish missing evidence from contradictory evidence. Fix only authorized defects and recheck affected dependencies.

Retain `review/self_critique_log.md` when a formal pass requires it.

## Output Contract

Return prioritized findings with source locators, impact and verification status.
For formal outputs follow the selected row in `references/task-routes.md`.

## Quality Bar

Record remaining BLOCK findings, verified fixes and review limits. Stop at the requested outcome and preserve required independent review.
Apply `references/academic-output-rubric.md`.

## Common Pitfalls

Do not impose a minimum number of passes or call repeated self-review independent confirmation.
