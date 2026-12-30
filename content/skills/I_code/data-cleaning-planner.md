---
id: data-cleaning-planner
stage: I_code
description: "Compatibility name for code-builder. Data Cleaning Planner."
inputs:
  - type: DatasetPlan
  - type: VariableSpec
  - type: AnalysisPlan
    required: false
outputs:
  - type: CleaningPlan
    artifact: "data/cleaning_plan.md"
tools: [filesystem, code-runtime]
tags: [code, data, cleaning, missingness, validation]
domain_aware: true
---

# Data Cleaning Planner

## Purpose

Use `skills/I_code/code-builder.md` for this request.

## Process

Select only the relevant part of `references/methods/data-preparation.md`. I3 · Clean a source or link several sources and reconcile the sample.
Preserve the requested scope and formal task outputs.
