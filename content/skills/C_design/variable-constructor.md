---
id: variable-constructor
stage: C_design
description: "Compatibility name for study-designer. Variable Constructor."
inputs:
  - type: DesignSpec
  - type: AnalysisPlan
  - type: HypothesisSet
    required: false
  - type: DatasetPlan
    required: false
outputs:
  - type: VariableSpec
    artifact: "design/variable_spec.md"
tools: [filesystem, metadata-registry]
tags: [design, variables, operationalization, measures, coding]
domain_aware: true
---

# Variable Constructor

## Purpose

Use `skills/C_design/study-designer.md` for this request.

## Process

Select only the relevant part of `references/methods/variable-specification.md`. C3 · Map chosen measures to columns, units, coding and derivations or document a codebook. For formal tasks keep `references/stage-C-design.md`.
Preserve the requested scope and formal task outputs.
