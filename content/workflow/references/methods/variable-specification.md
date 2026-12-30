# Specify and document variables

In an accounting package with an installed subject overlay,
apply only the subject checks in `skills/C_design/variable-constructor.md` when relevant.

## C3 · Define analysis variables

Keep coding separate from sample selection. Distinguish an observed zero, a
structurally undefined ratio, missing inputs and a failed range check. Record
the reason alongside an unavailable value. A missing code never authorizes
exclusion or imputation. Leave those decisions to the agreed analysis plan.

1. Map each question to the required outcomes, exposures, mediators, moderators,
   covariates, fixed effects and interactions. Keep only applicable roles. Explain
   each adjustment relative to the estimand under `references/stage-C-design.md`.
2. Record source, version, column, observation unit, measurement window, valid
   values, reference categories, missing codes and proxy limitations. Reuse
   dictionary IDs. Distinguish observed columns from proposed ones.
3. Specify transformations in execution order. Include input IDs, exact formula,
   scoring directions, unit conversions, aggregation level, lags, eligibility,
   missingness and undefined cases. For a ratio, specify how a zero denominator
   is represented. Record eligibility only if the analysis plan defines it.
4. Trace timing from source to model. Check for post-treatment adjustment, data
   leakage, incompatible units, redundant predictors and transformations that
   change comparability across groups or model versions. Flag any unresolved
   conflict with the agreed analysis before implementation.

| Variable ID | Role and rationale | Source field and unit | Timing | Coding or formula | Missing and edge cases | Limit |
|---|---|---|---|---|---|---|

### Formal outputs

- `VariableSpec`: write `RESEARCH/[topic]/design/variable_spec.md`.

## Document all fields in the codebook

- Inventory identifiers, administrative fields, instrument items, design fields,
  weights and derived columns by dataset version and state (raw, cleaned and
  analysis-ready). Reconcile names with source headers. Preserve original names
  alongside normalized names, units, formats, labels and value mappings.
- Map items and skip logic to field IDs. Distinguish refusal, unknown, structural
  absence and system missingness. Preserve meaningful zeros and source codes.
- Link each derived field to the approved formula, input IDs and version in the
  variable specification or transformation log. Include the exact rule if the
  codebook must stand alone. Flag conflicts for review.
- Record additions, renames, recodes and removals with version, date and reason.
  Keep restricted identifiers and record values out of shared examples.

| Field ID and state | Label | Type and unit | Range or categories | Missing codes | Source or derivation |
|---|---|---|---|---|---|

### Formal outputs

- `DataDictionary`: write `RESEARCH/[topic]/design/data_dictionary.md`.
