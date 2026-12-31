---
id: fulltext-fetcher
stage: B_literature
description: "Compatibility name for paper-extractor. Full-text Fetcher."
inputs:
  - type: ScreeningDecisionLog
  - type: SearchResults
    required: false
outputs:
  - type: FullTextStatus
    artifact: "screening/full_text.md"
  - type: RetrievalManifest
    artifact: "retrieval_manifest.csv"
tools: [filesystem, fulltext-retrieval]
tags: [literature, fulltext, open-access, retrieval, PRISMA, Zotero]
domain_aware: false
---

# Full-text Fetcher

## Purpose

Use `skills/B_literature/paper-extractor.md` for this request.

## Process

Select only the relevant part of `references/methods/full-text.md`. B2 · Resolve a missing body or document access in retrieval_manifest.csv.
Preserve the requested scope and formal task outputs.
