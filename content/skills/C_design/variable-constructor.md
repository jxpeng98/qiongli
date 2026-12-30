---
id: variable-constructor
stage: C_design
description: "Translate constructs and hypotheses into an operational variable specification with coding, units, and derivation rules."
inputs:
  - type: DesignSpec
    description: "Study design describing constructs, measures, and units"
  - type: AnalysisPlan
    description: "Planned estimands, model structure, and outcome definitions"
  - type: HypothesisSet
    description: "Hypotheses defining focal relationships"
    required: false
  - type: DatasetPlan
    description: "Preferred data source and coverage constraints"
    required: false
outputs:
  - type: VariableSpec
    artifact: "design/variable_spec.md"
constraints:
  - "Must separate outcome, treatment, moderator, mediator, and control variables"
  - "Must identify source column, unit, coding, and transformation for each variable"
  - "Must flag proxies and unverifiable constructs explicitly"
failure_modes:
  - "Constructs cannot be operationalized with available data"
  - "Variable definitions leak post-treatment information into baseline covariates"
tools: [filesystem, metadata-registry]
tags: [design, variables, operationalization, measures, coding]
domain_aware: true
---

# Variable Constructor Skill

## Purpose

Specify how chosen measures become analysis variables, with reproducible coding
and derivations.

## Related Task IDs

- `C3` analysis plan and variable specification

## When to Use

Map columns, units, transformations and model roles. To choose or justify the
measure itself, use `skills/C_design/variable-operationalizer.md`. For a complete
inventory of fields across data versions, use `data-dictionary-builder`.

## Inputs

Reuse the design, analysis plan, hypotheses where applicable, chosen measures,
source schemas and available dictionary. Mark unknown fields as pending.

## Process

1. Map each question to the required outcomes, exposures, mediators, moderators,
   covariates, fixed effects and interactions. Keep only applicable roles. Explain
   each adjustment relative to the estimand under `references/stage-C-design.md`.
2. Record source, version, column, observation unit, measurement window, valid
   values, reference categories, missing codes and proxy limitations. Reuse
   dictionary IDs. Distinguish observed columns from proposed ones.
3. Specify transformations in execution order. Include input IDs, exact formula,
   scoring directions, unit conversions, aggregation level, lags, eligibility,
   missingness and undefined cases. For a ratio, specify how a zero denominator
   is represented and how it affects eligibility.
4. Trace timing from source to model. Check for post-treatment adjustment, data
   leakage, incompatible units, redundant predictors and transformations that
   change comparability across groups or model versions. Flag any unresolved
   conflict with the agreed analysis before implementation.

| Variable ID | Role and rationale | Source field and unit | Timing | Coding or formula | Missing and edge cases | Limit |
|---|---|---|---|---|---|---|

## Output Contract

- `VariableSpec`: write `RESEARCH/[topic]/design/variable_spec.md`.
- Apply `references/academic-output-rubric.md` for evidence, gaps and claim strength.

## Quality Bar

A second analyst can reproduce each variable from identified inputs and tell
which decisions are pending. Check formulas against available boundary cases.
Keep the C3 analysis plan consistent with the specification.

## Common Pitfalls

Do not treat a mediator as a baseline control, substitute an unlabeled proxy,
or silently standardize an outcome separately in incomparable samples.
