# Choose a measure or specify variables

Use **C1** to choose what to observe. For an existing measure, go straight to
**C3** for data fields or to **Codebook** for an inventory.

## C1 · Choose a measure

Apply `references/stage-C-design.md` to each consequential measurement choice.

1. Identify the construct's dimensions, level and role. Compare feasible items,
   observations or proxies with the intended interpretation. Explain what each
   alternative omits and whether a proxy would narrow the claim.
2. Inspect the original measure and applicable validation evidence, including
   source, version, population and context. Check content coverage, structure,
   criterion evidence, sensitivity to change, burden and permissions as relevant.
   When evidence is missing, request the instrument or seek authorized validation
   studies before claiming support.
3. Justify the reliability evidence for this use, such as internal consistency,
   agreement or stability. Report estimates only with their source and sample.
   A coefficient alone cannot establish construct validity.
4. For translations, adaptations or new measures, record the original, each
   change, rationale, checks completed and remaining validation needs. Consider
   response bias, shared method, time mismatch and comparability across groups.
   Separate proposed piloting from observed performance.

| Construct and dimension | Measure, version and item or source | Population and timing | Evidence and locator | Decision and limit |
|---|---|---|---|---|

### Formal outputs

- `OperationalizationMap`: write `RESEARCH/[topic]/design/operationalization.md`.

### Method Diagnostics

- Produce or consume `RESEARCH/[topic]/design/method-diagnostic-report.md` and `RESEARCH/[topic]/design/validity-threat-matrix.md` when design choices affect inference, measurement, or analysis.
- Cover construct validity, internal validity, external validity, statistical conclusion validity, measurement validity, data leakage, missingness, confounding, and selection bias.
- If method details are insufficient, write explicit insufficient-input notes instead of guessing.

## C3 · Define analysis variables

Optional subject check · `skills/C_design/variable-constructor.md` (accounting). Apply only the relevant checks from an installed overlay.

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

## Codebook · Document all fields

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
