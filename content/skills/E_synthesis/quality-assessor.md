---
id: quality-assessor
stage: E_synthesis
description: "Compatibility name for evidence-synthesizer. Quality Assessor."
inputs:
  - type: ExtractionTable
outputs:
  - type: QualityTable
    artifact: "quality_table.md"
  - type: GRADESummary
    artifact: "grade_sof.md"
tools: [filesystem]
tags: [synthesis, quality, risk-of-bias, GRADE, RoB2, ROBINS-I]
domain_aware: false
---

# Quality Assessor

## Purpose

Use `skills/E_synthesis/evidence-synthesizer.md` for this request.

## Process

Select only the relevant part of `references/stage-E-synthesis.md`. E4 or appraisal · Assess bias, certainty and limitations for each outcome.
Preserve the requested scope and formal task outputs.
