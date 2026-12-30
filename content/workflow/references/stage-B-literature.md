# Stage B — Literature & Related Work (B1–B6)

This stage builds the *evidence base* for positioning: search → screening → extraction → mapping → related work narrative.

For a formal task use its output row in `references/workflow-contract.md`.
Q4 requires reproducible queries, eligibility decisions and logs. Prepare
review counts for G2 as work proceeds.

## Literature Provider Contract

Choose the review question and corpus before choosing a pipeline: targeted
reading, narrative/integrative review, scoping review, systematic review and
living update are different outcomes. Use `references/discipline-guidance.md`
for relevant terminology, databases and source types. A scoping review does not
automatically need pooled effects; a targeted bibliography is not a systematic review.

For formal reviews, keep records, reports and studies distinct. Link preprints,
protocols, follow-up reports, corrections and overlapping cohorts to their study
without discarding their provenance. Check consequential corrections/retractions
when verifying a source. Record untranslated/unretrieved material as an access
limit, not automatically as an exclusion on scientific grounds.

Pilot eligibility and extraction on available material when it can expose an
ambiguous rule; preserve the protocol's reviewer/independence requirements.
Resolve disagreements explicitly and retain reasons. A single agent cannot
claim two independent screeners. An update preserves the previous search cutoff,
query changes and new versus previously screened records.

| Owner | Responsibility |
|---|---|
| `scholarly-search` | Strategy, search log, results and initial deduplication |
| `citation-graph` | Snowball log, append discoveries and identity decisions |
| `metadata-registry` | Verified bibliography, append identity decisions |
| `fulltext-retrieval` | Retrieval manifest and full-text screening evidence |

Use configured MCP/provider adapters where available. Follow
`references/literature-provider-routing.md` for Host search and authorization.
Keep provenance separate. Manual spot checks are supplemental evidence.

## B1 — Systematic review

1. Fix the question, eligibility, protocol and amendments in `protocol.md`
   using `templates/protocol-template.md`. Verify registration status and prior
   access. External registration requires separate authorization. Date each
   amendment and give its reason. Include citation tracing (B3) and grey
   literature according to the protocol.
   Record actual searches in `templates/search-log.md` for `search_log.md`.
   Reconcile duplicates. Apply the mode-aware gates in
   `references/methods/search-execution.md` to `search_diagnostics.md`
   before any review-grade screening or coverage claim.
2. Use the decision tables in `references/methods/screening.md` for both passes.
   Keep reasons, flags, unresolved reports and PRISMA flow counts reconcilable.
   Use `references/methods/full-text.md` for retrieval and inspected scope.
3. Use `references/methods/reading-notes.md` for anchored extraction. Link every
   included study to notes, `extraction_table.md` and `quality_table.md`.
   Cross-check the bibliography and `synthesis_matrix.md` before drawing
   conclusions in `synthesis.md`. Follow E4 for appraisal and E5 for integration.
   Use B5 for bibliographic verification. Reconcile records, reports and
   studies with the flow diagram and reporting checklist at G2.

### Record schemas

Keep stable IDs, exact query links and timestamps with offsets. In
`search_results.csv` retain one row per record.

```csv
record_id,source,query_id,retrieved_at,title,authors,year,venue,doi,url,abstract
```

Use the exact headers from the corresponding CSV templates.

- `dedup_log.csv` uses `templates/dedup-log.csv`. For each `merge`,
  `drop_duplicate` or `keep_separate` retain matching evidence and resolver.
  B3 extends the same results, deduplication and snowball logs.
- `retrieval_manifest.csv` uses `templates/retrieval-manifest.csv`. Preserve
  every attempt and version, including failures. Reuse the B1/B2 record for
  the same attempt. Align status with screening and keep the citekey stable
  across notes and the B1/B2/B5 bibliography.

### Coverage and access

Report discovery coverage across providers, queries, known items and citation
tracing separately from full-text access coverage for reports sought. Neither
proves absolute completeness. A result from `native_fulltext_queries` or a
Zotero attachment is a candidate until retrieval and identity are verified.
Keep parsing warnings, source digests and passage anchors. Mark records with
only bibliographic information as `metadata_only`.

## B1_5 — Expand concepts

Use B1_5 in `references/methods/search-expansion.md` to group synonyms,
controlled terms and near misses, then test the revised seed query.

## B2 — Targeted reading

For one or more papers use B2 in `references/methods/reading-notes.md`. Match
`notes/{citekey}.md` to the bibliography and manifest. In the formal comparison
matrix and summary preserve source anchors, access limits and inference strength
(`direct_evidence`, `reasonable_inference`, `unsupported_gap`). Targeted reading
alone cannot support a systematic-review claim.

## B3 — Trace citations

Use B3 in `references/methods/search-expansion.md` for seed selection, both
directions, marginal yield and stopping. Reconcile `snowball_log.md` with
the result and deduplication tables.

## B4 — Related work

Organize the section around the argument. Use chronology where development
over time matters. Cite support for each distinction and explain how this
work differs from its closest alternatives.

## B5 — Reference delivery

Resolve edition, citekeys and metadata in `references/methods/bibliography.md`.
Use `references/methods/reference-exchange.md` for requested formats or library
actions. Preserve unresolved conflicts. Exporting a file or previewing a change
does not authorize import. Zotero writes require explicit receipt-bound approval.

## B6 — Map the field

Reuse B2 notes and B5 citekeys where available. Use B6 in
`references/methods/reading-notes.md` to map concept streams, sources,
contradictions and gaps within documented coverage.
