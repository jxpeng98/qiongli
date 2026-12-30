# Trace citations and record stopping decisions

## Provider Ownership Boundary

`citation-graph` owns citation expansion. The controller may append candidates
to `search_results.csv` and dedup decisions to `dedup_log.csv`, but final
reference state remains owned by `metadata-registry`.

If `target_paper_id` is absent, derive seed identifiers from:

- `RESEARCH/[topic]/search_results.csv`
- `RESEARCH/[topic]/bibliography.bib`
- `RESEARCH/[topic]/notes/*.md`
- `RESEARCH/[topic]/search_diagnostics.md`

Use DOI, OpenAlex ID, Semantic Scholar ID, arXiv ID, PMID, or PMCID before title
lookup.

## Inputs

- `SearchResults`: candidate or included records.
- `SearchDiagnostics`: optional coverage gaps, known-item misses, and weak
  concept streams.
- If inputs are missing or insufficient, write
  `RESEARCH/[topic]/context/gap_notes.md` and ask for seed records,
  diagnostics, or scope decisions instead of inventing seed papers.
- Treat citation graph records, search results, bibliography entries, and notes
  as evidence sources. Keep unsupported assumptions visibly marked.

## Method

### 1. Select seeds with rationale

Select seeds across streams, methods, and time periods. Each seed row must
include `seed_selection_reason`.

Allowed reasons:

- `known_item_missing_followup`
- `provider_undercoverage`
- `concept_stream_gap`
- `high_value_included_record`
- `seminal_record`
- `recent_review`
- `manual_protocol_seed`

Do not choose seeds solely by citation count when diagnostics identify coverage
gaps.

### 2. Run forward and backward tracing

For each seed, request forward citations and backward references from
`citation-graph`. Preserve direction, provider, seed ID, and retrieval round.

Minimum candidate row fields:

```csv
record_id,source,query_id,retrieved_at,title,authors,year,venue,doi,url,abstract
```

Use query IDs such as `snowball_round1_forward` and
`snowball_round1_backward` so downstream screening can trace provenance.

### 3. Append dedup decisions

Append to `RESEARCH/[topic]/dedup_log.csv`:

```csv
candidate_record_id,canonical_record_id,decision,match_basis,resolver,notes
```

Valid decisions:

- `merge`
- `drop_duplicate`
- `keep_separate`
- `exclude_scope_drift`
- `defer_screening`

### 4. Record saturation status

Each round in `RESEARCH/[topic]/snowball_log.md` must include
`saturation_status`.

Allowed values:

- `open`
- `near_saturation`
- `saturated`
- `scope_drift`
- `provider_failure`
- `budget_limit`

Stop when a round is saturated, drifting outside scope, blocked by provider
failure, or outside the agreed budget.

### Formal outputs

- `SnowballLog`: write `RESEARCH/[topic]/snowball_log.md`.
- `SearchResults`: append-ready updates for
  `RESEARCH/[topic]/search_results.csv`.
- `DedupLog`: append decisions to `RESEARCH/[topic]/dedup_log.csv`.
- Preserve `RESEARCH/[topic]/search_diagnostics.md` flags in seed-selection
  notes when present.
- Separate finding, interpretation, and implication in narrative summaries.
- Do not invent citations, records, abstracts, citation counts, provider
  results, sample sizes, statistics, or reviewer comments.
- Apply `references/academic-output-rubric.md` before finalizing scholarly prose
  or review artifacts.

## Quality Bar

- [ ] Every seed has a `seed_selection_reason`.
- [ ] Forward and backward directions are attempted or explicitly blocked with a
      provider reason.
- [ ] Every round has `saturation_status`.
- [ ] New candidates are append-ready for `search_results.csv`.
- [ ] Dedup decisions are append-ready for `dedup_log.csv`.
- [ ] Scope drift is recorded instead of silently added to the corpus.

## Common pitfalls

| Pitfall | Problem | Fix |
| --- | --- | --- |
| Citation-count-only seeds | Reinforces dominant streams | Seed from diagnostics and included records |
| No saturation status | Snowballing never has a stopping rule | Record round status and stop condition |
| Replacing search results | Provenance is lost | Append candidates with snowball query IDs |
| Skipping dedup log | PRISMA counts drift | Append every merge/drop/keep decision |
| Adding everything | Corpus becomes off-scope | Use `exclude_scope_drift` decisions |
