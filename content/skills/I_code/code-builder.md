---
id: code-builder
stage: I_code
description: "Plan, implement or reproduce the requested analysis with an explicit link from source data to reported outputs."
inputs:
  - type: AnalysisPlan
  - type: DomainProfile
    required: false
outputs:
  - type: AnalysisCode
    artifact: "analysis/"
tools: [filesystem, code-runtime]
tags: [code, implementation, multi-language, domain-profiles, reproducibility]
domain_aware: true
---

# Prepare data and run analyses

## Purpose

Plan, implement or reproduce the requested analysis with an explicit link from source data to reported outputs.

## When to Use

- I1–I2 · Implement a method or reproduce a published analysis → `references/stage-I-code.md`.
- I5 · Define inputs, outputs, invariants and failure cases → `references/methods/code-specification.md`.
- I6 · Plan a locked specification and its checks → `references/methods/code-planning.md`.
- I7 · Record execution, profiling and rerun evidence → `references/methods/code-execution.md`.
- I3 · Clean a source or link several sources and reconcile the sample → `references/methods/data-preparation.md`.
- Estimate a model and check assumptions, uncertainty and sensitivity → `references/methods/statistics.md`.

## Inputs

Use the analysis plan, variable definitions, authorized inputs, environment and expected result. Keep restricted records local.

## Process

Identify the estimand, unit and data lineage first. Preserve raw inputs and version the transformations. Separate planned diagnostics from checks run on the actual data.

Preserve `RESEARCH/[topic]/analysis/` for analysis code. For the selected `method_templates` preserve `required_artifacts`, `failure_modes`, required diagnostics and reporting fields. Follow `references/stage-I-code.md` for Q4 and project boundaries.

## Output Contract

Return the requested plan, code or observed results. Keep commands, dependencies and data lineage reproducible.
For formal outputs follow the selected row in `references/task-routes.md`.

## Quality Bar

Code and results agree on units, sample flow, uncertainty and model assumptions. Report the command, environment and checks actually run.
Apply `references/academic-output-rubric.md`.

## Common Pitfalls

Do not choose cleaning or modelling rules by the desired result. A runnable script alone cannot establish reproducibility.
