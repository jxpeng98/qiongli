---
id: analysis-interpreter
stage: F_writing
description: "Compatibility name for manuscript-architect. Analysis Interpreter."
inputs:
  - type: StatsReport
    required: false
  - type: EvidenceTable
    required: false
  - type: AnalysisPlan
    required: false
  - type: RobustnessPlan
    required: false
outputs:
  - type: ResultInterpretation
    artifact: "manuscript/results_interpretation.md"
tools: [filesystem]
tags: [writing, results, interpretation, robustness, uncertainty]
domain_aware: true
---

# Analysis Interpreter

## Purpose

Use `skills/F_writing/manuscript-architect.md` for this request.

## Process

Select only the relevant part of `references/methods/interpretation.md`. F3 · Interpret results, effect magnitude and implications in the discussion.
Preserve the requested scope and formal task outputs.
