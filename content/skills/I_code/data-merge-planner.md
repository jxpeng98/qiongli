---
id: data-merge-planner
stage: I_code
description: "Define dataset join strategy, key validation, and provenance controls for multi-source empirical workflows."
inputs:
  - type: DatasetPlan
    description: "Selected datasets and expected linkages"
  - type: VariableSpec
    description: "Variable-level definitions and source ownership"
  - type: CleaningPlan
    description: "Cleaning assumptions that affect merge readiness"
    required: false
outputs:
  - type: MergePlan
    artifact: "data/merge_plan.md"
constraints:
  - "Must identify join keys, cardinality expectations, and unmatched-record handling"
  - "Must document the order of merges and post-merge validation checks"
  - "Must preserve source provenance for each merged field"
failure_modes:
  - "Join keys are non-unique or unstable across sources"
  - "Merge order changes the analysis sample without being documented"
tools: [filesystem, code-runtime]
tags: [code, data, merge, joins, provenance]
domain_aware: true
---

# Data Merge Planner Skill

## Purpose

Define how sources link and how the resulting sample and field provenance
will be verified.

## Related Task IDs

- `I3` data pipeline

## When to Use

Plan joins, link waves or investigate sample changes. Use
`data-cleaning-planner` for within-source rules. If a formal I3 run has one
source, document why no join applies. Keep the outputs in `references/stage-I-code.md`.

## Inputs

Use the dataset plan, access and linkage permissions, source versions and states,
variable specification and any cleaning plan. Do not access records to fill a
planning gap without authorization.

## Process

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

## Output Contract

- `MergePlan`: write `RESEARCH/[topic]/data/merge_plan.md`.
- Apply `references/academic-output-rubric.md` for evidence, gaps and claim strength.

## Quality Bar

Each link has testable expectations and a response to failure. Reconcile the
sample flow with the intended analysis population and source provenance.

## Common Pitfalls

A left join may duplicate base rows. Equal row counts can hide mismatched units.
Never silently drop unmatched cases, deduplicate repeated measures or let an
automatic suffix decide which source supplies a variable.
