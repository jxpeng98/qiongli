# Expand a search using concepts or citations

## B1_5 · Build and test vocabulary

For each concept bucket, record the construct, alternative spellings, phrases,
controlled vocabulary, near misses and exclusions. Combine synonyms with OR,
distinct concepts with AND. Add limits only when justified by the protocol.
Retain a neutral draft and document field and syntax changes for each provider.

Check a known seed by stable identifier. Log expected match, actual recall
(yes, no or untested), and which term, filter or coverage issue explains a miss.
Record a query gap before revising the affected bucket or excluding an
out-of-scope seed. Preserve both versions. Hand the draft, filters, exclusions,
recall and unresolved gaps to the search workflow. For B1_5, use
`RESEARCH/[topic]/literature/concept_extraction.md`.

## B3 · Trace citations

`citation-graph` supplies citation edges. Start with a confirmed seed from
notes, results or bibliography, preferring a stable ID over a title. Carry
`search_diagnostics.md` flags and a `seed_selection_reason` for each seed,
such as an undercovered stream or a protocol choice. Do not invent seeds.

For each backward or forward round, record the seed, provider, direction,
date, identifiers, scope and new eligible records. Keep unresolved identities
separate. Append candidates with provenance to `RESEARCH/[topic]/search_results.csv`
and merge, drop_duplicate or keep_separate decisions with basis and canonical
ID to `RESEARCH/[topic]/dedup_log.csv`. Track scope exclusions or deferred
screening separately. `metadata-registry` retains bibliography ownership.

Log marginal yield, duplicate counts, scope drift and stopping rationale in
`RESEARCH/[topic]/snowball_log.md`. Use `saturation_status` values `open`,
`near_saturation`, `saturated`, `scope_drift`, `provider_failure` or `budget_limit`.
Only claim saturation against a stated criterion with adequate coverage.
A failed provider or exhausted budget cannot establish it.
