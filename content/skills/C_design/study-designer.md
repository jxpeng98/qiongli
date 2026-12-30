---
id: study-designer
stage: C_design
description: "Choose a design and an analysis that can address the question with the available material."
inputs:
  - type: RQSet
  - type: TheoreticalFramework
    required: false
outputs:
  - type: DesignSpec
    artifact: "study_design.md"
  - type: AnalysisPlan
    artifact: "analysis_plan.md"
  - type: DataManagementPlan
    artifact: "data_management_plan.md"
  - type: Instruments
    artifact: "instruments/"
  - type: Preregistration
    artifact: "preregistration.md"
tools: [filesystem, metadata-registry]
tags: [design, sampling, measures, analysis-plan, preregistration]
domain_aware: true
---

# Design a study

## Purpose

Choose a design and an analysis that can address the question with the available material.

## When to Use

- C1–C3 · Choose design, sampling, instruments or analysis for this claim → `references/stage-C-design.md`.
- C1_5 or C3_5 · Specify competing accounts and decisive sensitivity checks → `references/methods/design-checks.md`.
- C1 · Choose or validate a measure for a construct → `references/methods/measurement.md`.
- C3 · Map chosen measures to columns, units, coding and derivations or document a codebook → `references/methods/variable-specification.md`.
- C4 · Evaluate feasible datasets, access and coverage → `references/methods/dataset-selection.md`.
- C4 data management or C5 preregistration · Document governance, prior inspection and changes → `references/methods/protocol.md`.

## Inputs

Use the intended claim, unit, comparison or interpretive target, sources, timing, ethics status and any locked protocol.

## Process

Explain the weakest assumption, a credible rival and the observation that would change the decision. Distinguish planning permission from permission to access data.

For consequential design decisions, document construct validity, internal and external validity, statistical conclusion validity, measurement, data leakage, missingness, confounding and selection in `design/method-diagnostic-report.md` and `design/validity-threat-matrix.md`. Explain inapplicable items.

For formal Q1, use `standards/quality-gate-contract.yaml`. Record `q1_rq_method_alignment` in `quality-gate-report.md` under `semantic_checks`. Anchor the RQ-method-outcome matrix with structured evidence. Each `evidence_refs` item needs `artifact`, `anchor` and `supports`. Missing required evidence blocks the gate.

## Output Contract

Give the selected design decision and its limits. A variable definition needs units, derivation and missing-value rules.
For formal outputs follow the selected row in `references/task-routes.md`.

## Quality Bar

Every question maps to a supported method and evidence source. A complete draft can still have pending access, review or registration.
Apply `references/academic-output-rubric.md`.

## Common Pitfalls

Do not invent sample sizes, treat repeated records as independent or backdate a registration.
