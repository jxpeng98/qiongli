---
id: paper-screener
stage: B_literature
description: "Compatibility name for academic-searcher. Paper Screener."
inputs:
  - type: SearchResults
  - type: RQSet
  - type: SearchDiagnostics
    required: false
outputs:
  - type: ScreeningDecisionLog
    artifact: "screening/title_abstract.md"
  - type: FullTextScreening
    artifact: "screening/full_text.md"
  - type: PRISMAFlowData
    artifact: "screening/prisma_flow.md"
tools: [filesystem, screening-tracker]
tags: [literature, screening, PRISMA, inclusion-exclusion, diagnostics]
domain_aware: false
---

# Paper Screener

## Purpose

Use `skills/B_literature/academic-searcher.md` for this request.

## Process

Select only the relevant part of `references/methods/screening.md`. B1 screening · Check search_diagnostics.md before eligibility decisions. Respect `search_diagnostics.md` and the review protocol.
Preserve the requested scope and formal task outputs.
