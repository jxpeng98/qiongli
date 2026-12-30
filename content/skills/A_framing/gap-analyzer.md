---
id: gap-analyzer
stage: A_framing
description: "Compatibility name for question-refiner. Gap Analyzer."
inputs:
  - type: LiteratureCorpus
  - type: SearchResults
outputs:
  - type: GapAnalysis
    artifact: "gap_analysis.md"
tools: [filesystem, scholarly-search]
tags: [framing, gap-analysis, positioning, FINER]
domain_aware: false
---

# Gap Analyzer

## Purpose

Use `skills/A_framing/question-refiner.md` for this request.

## Process

Select only the relevant part of `references/stage-A-framing.md`. A4 → A2 · Test the gap against contrary work and state the supported contribution.
Preserve the requested scope and formal task outputs.
