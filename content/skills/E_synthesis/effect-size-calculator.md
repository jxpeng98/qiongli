---
id: effect-size-calculator
stage: E_synthesis
description: "Compatibility name for evidence-synthesizer. Effect Size Calculator."
inputs:
  - type: ExtractionTable
  - type: VariableSpec
outputs:
  - type: EffectSizeTable
    artifact: "effect_size_table.md"
  - type: AnalysisCode
    artifact: "analysis/effect_size_calc.py"
tools: [filesystem, code-runtime]
tags: [meta-analysis, effect-size, statistics, synthesis, hedges-g, cohens-d]
domain_aware: true
---

# Effect Size Calculator

## Purpose

Use `skills/E_synthesis/evidence-synthesizer.md` for this request.

## Process

Select only the relevant part of `references/methods/meta-analysis.md`. E2 or E3_5 · Calculate effects or examine missing results and sensitivity.
Preserve the requested scope and formal task outputs.
