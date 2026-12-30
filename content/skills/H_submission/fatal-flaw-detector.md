---
id: fatal-flaw-detector
stage: H_submission
description: "Compatibility name for peer-review-simulation. Fatal Flaw Detector."
inputs:
  - type: Manuscript
outputs:
  - type: FatalFlawAnalysis
    artifact: "revision/fatal_flaw_analysis.md"
tools: [filesystem]
tags: [submission, fatal-flaw, desk-reject, quality-gate, pre-submission]
domain_aware: true
---

# Fatal Flaw Detector

## Purpose

Use `skills/H_submission/peer-review-simulation.md` for this request.

## Process

Select only the relevant part of `references/methods/manuscript-risks.md`. H4 · Triage threats, examine limitations and decide which claims still stand. For formal tasks keep `references/stage-H-submission.md`.
Preserve the requested scope and formal task outputs.
