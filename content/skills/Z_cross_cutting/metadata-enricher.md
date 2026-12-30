---
id: metadata-enricher
stage: Z_cross_cutting
description: "Compatibility name for citation-formatter. Metadata Enricher."
inputs:
  - type: PaperNotes
outputs:
  - type: Bibliography
    artifact: "bibliography.bib"
  - type: DedupLog
    artifact: "dedup_log.csv"
tools: [filesystem, metadata-registry]
tags: [cross-cutting, metadata, DOI, normalization, enrichment]
domain_aware: false
---

# Metadata Enricher

## Purpose

Use `skills/B_literature/citation-formatter.md` for this request.

## Process

Select only the relevant part of `references/methods/bibliography.md`. Resolve missing or conflicting bibliographic identity.
Preserve the requested scope and formal task outputs.
