---
id: robustness-planner
stage: C_design
description: "Compatibility name for study-designer. Robustness Planner."
inputs:
  - type: DesignSpec
  - type: AnalysisPlan
outputs:
  - type: RobustnessPlan
    artifact: "design/robustness_plan.md"
tools: [filesystem]
tags: [design, robustness, sensitivity-analysis, endogeneity, trustworthiness]
domain_aware: true
---

# Robustness Planner

## Purpose

Use `skills/C_design/study-designer.md` for this request.

## Process

Select only the relevant part of `references/methods/design-checks.md`. C1_5 or C3_5 · Specify competing accounts and decisive sensitivity checks. For formal tasks keep `references/stage-C-design.md`.
Preserve the requested scope and formal task outputs.
