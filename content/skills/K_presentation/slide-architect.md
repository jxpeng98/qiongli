---
id: slide-architect
stage: K_presentation
description: "Compatibility name for presentation-planner. Slide Architect."
inputs:
  - type: PresentationPlan
  - type: Manuscript
  - type: FigureSpecs
    required: false
outputs:
  - type: SlideDeckSpec
    artifact: "presentation/slide_deck_spec.md"
tools: [filesystem]
tags: [presentation, slides, design, assertion-evidence, layout-mapping]
domain_aware: false
---

# Slide Architect

## Purpose

Use `skills/K_presentation/presentation-planner.md` for this request.

## Process

Select only the relevant part of `references/stage-K-presentation.md`. K1 or K2 · Plan the narrative, evidence budget and slide layouts.
Preserve the requested scope and formal task outputs.
