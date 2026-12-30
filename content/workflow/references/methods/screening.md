# Screen records and reports

## Inputs

- `SearchResults`: `RESEARCH/[topic]/search_results.csv`.
- `RQSet` or protocol criteria: inclusion and exclusion rules.
- `SearchDiagnostics`: `RESEARCH/[topic]/search_diagnostics.md` when produced
  by `academic-searcher`.
- If inputs are missing or insufficient, write
  `RESEARCH/[topic]/context/gap_notes.md` and ask for the missing criteria,
  diagnostics, or candidate records instead of inventing criteria.
- Treat titles, abstracts, full-text evidence, metadata, and diagnostic flags as
  evidence sources. Keep unsupported assumptions visibly marked.

## Method

### 1. Check search readiness before screening

Inspect `search_diagnostics.md` when present.

| Diagnostic state | Screening behavior |
| --- | --- |
| no unresolved flags | proceed with review-grade screening |
| `known_item_missing` | triage may continue; review-grade claim blocks |
| `query_too_narrow` | triage may continue; copy limitation into screening notes |
| `provider_undercoverage` | triage may continue; do not claim exhaustive coverage |
| `weak screening readiness` | block review-grade screening until resolved or protocol-visible limitation is written |

If diagnostics are missing for a systematic-review or review-grade task, block
and request `search_diagnostics.md`. For targeted reading, continue only with a
visible limitation.

### 2. Title/abstract screening

`ScreeningDecisionLog` → `RESEARCH/[topic]/screening/title_abstract.md`.

Each row must preserve:

```markdown
| record_id | query_id | source | title | year | relevance_reason | diagnostic_flags | decision | exclusion_reason | notes |
|---|---|---|---|---|---|---|---|---|---|
```

Assign `include`, `exclude` or `uncertain`. Carry uncertain records forward.
At both stages, preserve diagnostic flags and relevance reasons. Give one
specific protocol criterion for each exclusion.

### 3. Full-text screening

After retrieval attempts, write `FullTextScreening` to
`RESEARCH/[topic]/screening/full_text.md`.

```markdown
| record_id | query_id | source | relevance_reason | decision | exclusion_reason | fulltext_status | diagnostic_flags | evidence_anchor | notes |
|---|---|---|---|---|---|---|---|---|---|
```

Use controlled `fulltext_status` values:

- `retrieved_oa`
- `retrieved_preprint`
- `abstract_only`
- `not_retrieved:paywall`
- `not_retrieved:embargo`
- `not_retrieved:broken_link`
- `not_retrieved:not_found`
- `not_retrieved:access_restricted`
- `not_retrieved:needs_provider`

Borderline records with `abstract_only` or `not_retrieved:*` must remain
visible in PRISMA counts and cannot be silently converted into included studies.

### 4. PRISMA flow data

Write `PRISMAFlowData` to `RESEARCH/[topic]/screening/prisma_flow.md`. Reconcile
counts against `search_results.csv`, `dedup_log.csv`, `title_abstract.md`, and
`full_text.md`.

Count records by source, after deduplication, screened and excluded. Track
reports sought, not retrieved, assessed and excluded by reason separately
from studies included. Link multiple reports of one study. For formal reporting
use G2 in `references/stage-G-compliance.md` and apply
`references/academic-output-rubric.md` to the review.
