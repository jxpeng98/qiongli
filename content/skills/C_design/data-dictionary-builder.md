---
id: data-dictionary-builder
stage: C_design
description: "Compatibility name for study-designer. Data Dictionary Builder."
inputs:
  - type: DesignSpec
  - type: Instruments
    required: false
outputs:
  - type: DataDictionary
    artifact: "design/data_dictionary.md"
tools: [filesystem]
tags: [design, data-dictionary, codebook, variables, metadata]
domain_aware: false
---

# Data Dictionary Builder

## Purpose

Use `skills/C_design/study-designer.md` for this request.

## Process

Select only the relevant part of `references/methods/variable-specification.md`. C3 · Map chosen measures to columns, units, coding and derivations or document a codebook. For formal tasks keep `references/stage-C-design.md`.
Preserve the requested scope and formal task outputs.
