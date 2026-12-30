---
id: paper-extractor
stage: B_literature
description: "Explain one paper or compare the mechanisms, methods and findings of several papers."
inputs:
  - type: ScreeningDecisionLog
  - type: FullTextAccess
outputs:
  - type: ExtractionTable
    artifact: "extraction_table.md"
  - type: PaperNotes
    artifact: "notes/"
tools: [filesystem, extraction-store]
tags: [literature, extraction, source-anchor, evidence-limit, structured-notes]
domain_aware: false
---

# Read and compare papers

## Purpose

Explain one paper or compare the mechanisms, methods and findings of several papers.

## When to Use

- B2 · Resolve a missing body or document access in retrieval_manifest.csv → `references/methods/full-text.md`.
- B2 · Extract anchored methods, results and limitations for a note → `references/methods/reading-notes.md`.
- B6 · Cluster papers by a stated comparison, preserving counterexamples → `references/methods/literature-map.md`.

## Inputs

Use the supplied excerpt, accessible text or verified notes with edition and location. Only seek missing material needed for this question.

## Process

Tie each conclusion to a source_anchor and evidence_limit. Mark unsupported_gap when metadata_only or abstract_only access cannot support a detail.

## Output Contract

Return an anchored note or comparison matrix. Mark unavailable sections and conflicting evidence.
For formal outputs follow the selected row in `references/task-routes.md`.

## Quality Bar

A reader can locate the observation, see what was inferred and distinguish a paper’s limitations from your critique.
Apply `references/academic-output-rubric.md`.

## Common Pitfalls

Retrieval is not an eligibility decision. Do not infer unseen methods from a title.
