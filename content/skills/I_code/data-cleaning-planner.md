---
id: data-cleaning-planner
stage: I_code
description: "Define executable data-cleaning rules covering validation, missingness, outliers, and harmonization."
inputs:
  - type: DatasetPlan
    description: "Selected datasets and access constraints"
  - type: VariableSpec
    description: "Operational variable definitions and expected coding"
  - type: AnalysisPlan
    description: "Planned estimators and assumptions sensitive to data quality"
    required: false
outputs:
  - type: CleaningPlan
    artifact: "data/cleaning_plan.md"
constraints:
  - "Must distinguish raw, intermediate, and analysis-ready data states"
  - "Must define missingness, duplicate, and invalid-value handling explicitly"
  - "Must preserve provenance for any irreversible cleaning decision"
failure_modes:
  - "Cleaning rules silently change estimands or sample definition"
  - "Outlier handling is justified only after looking at outcome effects"
tools: [filesystem, code-runtime]
tags: [code, data, cleaning, missingness, validation]
domain_aware: true
---

# Data Cleaning Planner Skill

## Purpose

Define reproducible cleaning rules for a source without changing the raw data.

## Related Task IDs

- `I3` data pipeline

## When to Use

Plan within-source validation, harmonization or exclusions. For linkage across
sources use `data-merge-planner`. Full I3 retains both plans and the pipeline in
`references/stage-I-code.md`.

## Inputs

Use the dataset plan, access conditions, variable specification, source dictionary
and applicable analysis plan. Without observed data, describe checks as planned.

## Process

1. Preserve immutable raw inputs. Define staged validation, cleaned derivatives
   and analysis-ready outputs with versioned lineage. Check expected columns,
   types, units, ranges, dates and cross-field constraints before conversion.
2. Identify the unit and expected key. Separate exact duplicates, conflicting
   records and legitimate repeated observations. Establish a documented source
   priority or quarantine ambiguous cases. Preserve the original record link.
3. Map missing codes and structural skips before computing rates by variable,
   record and relevant group. Examine patterns and implications for the estimand.
   Justify complete-case analysis, imputation or model-based handling against the
   design and assumptions in `references/stage-C-design.md`. Plan sensitivity
   checks for plausible departures. Rates alone cannot determine the mechanism.
4. Distinguish impossible values from plausible extremes and model influence.
   Verify against the source. Prespecify justified checks, thresholds and actions,
   including unresolved flags. Compare sensitivity where warranted. Preserve the
   agreed analysis and record deviations before reusing results.
5. Reuse the variable specification for units, scales, reverse coding, dates,
   currency bases and derived fields. Record conversion order and test boundaries.
   Supply a log for implementation. Leave observed counts blank until checked.

| Step and field | Rule and rationale | Source version | Affected records | N before and after | Validation and unresolved cases |
|---|---|---|---|---|---|

## Output Contract

- `CleaningPlan`: write `RESEARCH/[topic]/data/cleaning_plan.md`.
- Apply `references/academic-output-rubric.md` for evidence, gaps and claim strength.

## Quality Bar

Every irreversible decision is traceable to preserved inputs, a justified rule
and a sample-flow check. Reconcile units and key definitions with the merge plan.

## Common Pitfalls

Never overwrite raw records, convert a missing sentinel into a real measurement,
or select trimming, exclusion or imputation rules by their effect on results.
