---
id: limitation-auditor
stage: H_submission
description: "Compatibility name for peer-review-simulation. Limitation Auditor."
inputs:
  - type: DraftManuscript
  - type: MethodologicalFramework
outputs:
  - type: LimitationSection
    artifact: "revision/limitations_audit.md"
  - type: MitigationStrategy
    artifact: "revision/limitation_mitigations.md"
tools: [filesystem]
tags: [submission, limitations, rigorous, self-critique, boundary-conditions]
domain_aware: true
---

# Limitation Auditor

## Purpose

Use `skills/H_submission/peer-review-simulation.md` for this request.

## Process

Select only the relevant part of `references/methods/manuscript-risks.md`. H4 · Triage threats, examine limitations and decide which claims still stand. For formal tasks keep `references/stage-H-submission.md`.
Preserve the requested scope and formal task outputs.
