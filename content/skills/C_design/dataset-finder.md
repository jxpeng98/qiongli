---
id: dataset-finder
stage: C_design
description: "Compatibility name for study-designer. Dataset Finder."
inputs:
  - type: RQSet
  - type: DesignSpec
  - type: AnalysisPlan
    required: false
outputs:
  - type: DatasetPlan
    artifact: "design/dataset_plan.md"
tools: [filesystem, scholarly-search, metadata-registry]
tags: [design, data, datasets, feasibility, provenance]
domain_aware: true
---

# Dataset Finder

## Purpose

Use `skills/C_design/study-designer.md` for this request.

## Process

Select only the relevant part of `references/methods/dataset-selection.md`. C4 · Evaluate feasible datasets, access and coverage. For formal tasks keep `references/stage-C-design.md`.
Preserve the requested scope and formal task outputs.
