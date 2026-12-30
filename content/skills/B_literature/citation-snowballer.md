---
id: citation-snowballer
stage: B_literature
description: "Compatibility name for academic-searcher. Citation Snowballer."
inputs:
  - type: SearchResults
  - type: SearchDiagnostics
    required: false
outputs:
  - type: SnowballLog
    artifact: "snowball_log.md"
  - type: SearchResults
    artifact: "search_results.csv"
  - type: DedupLog
    artifact: "dedup_log.csv"
tools: [filesystem, citation-graph, scholarly-search]
tags: [literature, citations, snowballing, forward-backward, saturation]
domain_aware: false
---

# Citation Snowballer

## Purpose

Use `skills/B_literature/academic-searcher.md` for this request.

## Process

Select only the relevant part of `references/methods/search-expansion.md`. B3 · Trace a seed and append deduplicated records. Respect `search_diagnostics.md` and the review protocol.
Preserve the requested scope and formal task outputs.
