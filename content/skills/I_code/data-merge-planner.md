---
id: data-merge-planner
stage: I_code
description: "Compatibility name for code-builder. Data Merge Planner."
inputs:
  - type: DatasetPlan
  - type: VariableSpec
  - type: CleaningPlan
    required: false
outputs:
  - type: MergePlan
    artifact: "data/merge_plan.md"
tools: [filesystem, code-runtime]
tags: [code, data, merge, joins, provenance]
domain_aware: true
---

# Data Merge Planner

## Purpose

Use `skills/I_code/code-builder.md` for this request.

## Process

Select only the relevant part of `references/methods/data-preparation.md`. I3 · Clean a source or link several sources and reconcile the sample.
Preserve the requested scope and formal task outputs.
