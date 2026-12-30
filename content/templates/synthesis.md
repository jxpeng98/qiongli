# Evidence synthesis

Select the requested task. Use stable outcome, study, report and cohort IDs across files.

## E1 · Plan

`meta_analysis_plan.md` — [review, version, date, protocol and amendments]

| Outcome or theme | Definition and time | Eligible designs and grouping | Approach and rationale | Exclusions and fallback |
|---|---|---|---|---|

[Qualitative tradition, coding or narrative comparison, handling of divergent findings]
[Where pooling is justified · effect choice, direction, scale, conversions, adjustment,
multiple arms, clusters, repeat measures, missing data and overlap]
[Model, estimator, interval method, heterogeneity, moderators, sensitivity checks,
missing results, certainty, software and reproducible inputs]

## E2 · Effects

`effect_size_table.md` — [analysis unit, comparison and reference group]

| Study, report and cohort | Outcome and time | Source locator | Group sizes | Measure, scale and direction | yi | SE(yi) | Interval and level | Adjustment and covariates | Dependence or gap |
|---|---|---|---|---|---|---|---|---|---|

[Raw inputs by arm · event and non-event counts, or n, mean and SD.
For associations record r and n.] [Transformation, formula, small-sample correction,
uncertainty calculation, assumptions, code location and checks]
[Optional export columns · `outcome_id`, `study_id`, `yi`, `sei`]

## E3 · Executed results

`meta_analysis_results.md` — [run ID, date, data revision, software, script and output locators]
[Eligible and excluded sets with reasons, dependence handling and departures from plan]

| Outcome and time | Independent studies and N | Model and estimator | Measure, scale and estimate | Interval | Heterogeneity (I², τ², Q) | Figure or table |
|---|---|---|---|---|---|---|

[Moderator, subgroup and sensitivity results actually obtained, missing-results
assessment, certainty, plain-language magnitude, unresolved limits and failed runs]

## E5 · Synthesis matrix

`synthesis_matrix.md` — [review scope, included studies and version]

| Theme or relationship | Study and report IDs | Claim ID, version, locator and access limits | Direction and uncertainty | Context and comparability | Support or counterexample with reason | Gap |
|---|---|---|---|---|---|---|

[Pattern across studies, competing explanations, unexamined links, contradictory
cases, evidence limits and implications for `synthesis.md`]

Distinguish overlapping reports and unknown access from inspected absence.
Compare like outcomes and label untested mechanisms as hypotheses. Keep the
inference's own ID and its supporting claims. Counts alone cannot establish
certainty or novelty. For changed sources, follow **Re-review after a source
change** in `references/evidence-verification.md` through the affected prose.
