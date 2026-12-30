# Prepare analysis data

## I3 · Clean a single source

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

### Formal outputs

- `CleaningPlan`: write `RESEARCH/[topic]/data/cleaning_plan.md`.

## I3 · Link sources

1. Inventory each source's observation unit, time coverage, required fields,
   candidate keys, expected rows and distinct entities. Separate observed counts
   from assumptions. Choose a base population and justify join order.
2. For each link, map exact key columns on both sides. Check missing keys, types,
   padding, dates, uniqueness and overlap at the intended grain. Preserve leading
   zeros where meaningful. A participant ID alone may join different waves.
3. Specify join type, expected cardinality (1:1, 1:m, m:1, m:m), match expectation
   and unmatched handling on each side. Justify any many-to-many expansion and
   its effect on weighting. Stop the affected join on unexplained key collisions
   or expansion. Resolve through verified keys, a documented bridge or justified
   aggregation before continuing.
4. Check rows and distinct units before and after each join. Reconcile unmatched,
   duplicated and excluded records, missingness introduced, matched denominators
   and selection effects. Verify time alignment, field conflicts and sensitivity
   to order. Distinguish planned checks from observed results.
5. Trace every resulting field to its source, version and join step. Reuse the
   cleaning log for transformations. Document any precedence rules for collisions.

| Step and sources | Keys and unit | Type and cardinality | Match expectation | Before and after | Unmatched or expanded rows and action |
|---|---|---|---|---|---|

### Formal outputs

- `MergePlan`: write `RESEARCH/[topic]/data/merge_plan.md`.
