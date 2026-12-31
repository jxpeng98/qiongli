---
id: concept-extractor
stage: B_literature
description: "Compatibility name for academic-searcher. Concept Extractor."
inputs:
  - type: RQSet
  - type: PaperNotes
    required: false
outputs:
  - type: ConceptMap
    artifact: "literature/concept_extraction.md"
tools: [filesystem, scholarly-search]
tags: [literature, keywords, concepts, boolean-query, controlled-vocabulary]
domain_aware: true
---

# Concept Extractor

## Purpose

Use `skills/B_literature/academic-searcher.md` for this request.

## Process

Select only the relevant part of `references/methods/search-expansion.md`. B1_5 · Expand concepts and check seed recall.
Preserve the requested scope and formal task outputs.
