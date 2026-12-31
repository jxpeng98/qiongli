---
description: "Read a paper or excerpt, check a claim against the source, or prepare evidence-linked notes."
---

# Read a paper or check a claim

$ARGUMENTS

For an excerpt, answer from what was actually read. Compare the claim
with the study design, population, estimate and uncertainty. Cite the
decisive passage or table, include contrary evidence and say what remains
unknown. Stop without a search or project if that answers the question.

For claim-level reading records, `full_text` identifies evidence inspected in
the source body; it does not assert that the whole paper was obtained or read.
When only body excerpts are supplied, pair that existing label with an explicit
`partial body excerpt` scope and the inspected/missing sections in `source_anchor`
and Notes/limitations. Retain the packet's original access description separately;
do not copy free-form packet labels into a controlled template field. Do not count
excerpt-only access as a complete full-text retrieval in the corpus overview or
upgrade `retrieval_manifest.csv` status from this claim-level classification.

For a formal B2 run or necessary lookup, follow `references/stage-B-literature.md`
and `references/literature-provider-routing.md`. Check available tools and plan
before retrieval. Use `references/methods/full-text.md` for needed body access.
Record actual coverage in `retrieval_manifest.csv`. Check visible
`qiongli_literature_status` and update `qiongli_search_plan` before searching.
Keep provider capability, actual execution mode and source provenance separate.

Record `evidence_limit`: `full_text`, `abstract_only`, `metadata_only` or
`unavailable`. For manually supplied metadata, record the source separately.
An abstract-only note must remain visibly limited. Never invent citations, anchors, sample sizes, measurement
procedures, results or implications to complete a template.

Use B2 in `references/methods/reading-notes.md` for notes and the formal
rollups. Reuse the citekey across `bibliography.bib`,
`literature/paper_reading_summary.md` and `literature/paper_reading_matrix.md`.
Preserve Source Anchors and distinguish `direct_evidence`,
`reasonable_inference` and `unsupported_gap`. Appraise with E4 for formal
B2 or when requested. A direct answer does not complete B2.

For native saved-document recovery follow **Read saved documents** in
`references/methods/reading-notes.md`. Inspect actual capabilities before using
`qiongli_project_document_list` or `qiongli_project_document_read`. Reuse the
returned `readArguments`, current revision, path and whole-file hash. Check
saved source bindings before relying on earlier claims.

For a requested save use Save packets and notes in the reading guide.
Follow the separate source and note previews when retaining both. Preserve human text and verify receipts. For project records reconcile
changed sources and dependent claims in `references/academic-graph-continuity.md`.
