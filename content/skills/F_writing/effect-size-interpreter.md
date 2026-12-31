---
id: effect-size-interpreter
stage: F_writing
description: "Compatibility name for manuscript-architect. Effect Size Interpreter."
inputs:
  - type: StatsReport
  - type: AnalysisPlan
    required: false
outputs:
  - type: EffectInterpretation
    artifact: "manuscript/effect_interpretation.md"
tools: [filesystem]
tags: [writing, effect-size, interpretation, practical-significance, magnitude]
domain_aware: true
---

# Effect Size Interpreter

## Purpose

Use `skills/F_writing/manuscript-architect.md` for this request.

## Process

Select only the relevant part of `references/methods/interpretation.md`. F3 · Interpret results, effect magnitude and implications in the discussion.
Preserve the requested scope and formal task outputs.
