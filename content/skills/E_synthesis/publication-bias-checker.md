---
id: publication-bias-checker
stage: E_synthesis
description: "Compatibility name for evidence-synthesizer. Publication Bias Checker."
inputs:
  - type: EvidenceTable
outputs:
  - type: PublicationBiasReport
    artifact: "synthesis/publication_bias.md"
tools: [filesystem, stats-engine]
tags: [synthesis, publication-bias, funnel-plot, fail-safe-N, trim-and-fill]
domain_aware: false
---

# Publication Bias Checker

## Purpose

Use `skills/E_synthesis/evidence-synthesizer.md` for this request.

## Process

Select only the relevant part of `references/methods/meta-analysis.md`. E2 or E3_5 · Calculate effects or examine missing results and sensitivity.
Preserve the requested scope and formal task outputs.
