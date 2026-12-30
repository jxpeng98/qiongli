---
id: literature-mapper
stage: B_literature
description: "Compatibility name for paper-extractor. Literature Mapper."
inputs:
  - type: ExtractionTable
outputs:
  - type: LiteratureMap
    artifact: "literature/literature_map.md"
tools: [filesystem]
tags: [literature, taxonomy, mapping, related-work, clustering, evidence-limit]
domain_aware: false
---

# Literature Mapper

## Purpose

Use `skills/B_literature/paper-extractor.md` for this request.

## Process

Select only the relevant part of `references/methods/literature-map.md`. B6 · Cluster papers by a stated comparison, preserving counterexamples. Preserve the exact machine-readable rows in `templates/literature-map.md`.
Preserve the requested scope and formal task outputs.
