---
id: beamer-builder
stage: K_presentation
description: "Compatibility name for presentation-planner. Beamer Builder."
inputs:
  - type: SlideDeckSpec
  - type: Bibliography
    required: false
  - type: FigureSpecs
    required: false
outputs:
  - type: BeamerDeck
    artifact: "presentation/beamer/"
  - type: BibTeXFile
    artifact: "presentation/slides.bib"
tools: [filesystem, code-runtime]
tags: [presentation, beamer, latex, PDF, citations, math]
domain_aware: false
---

# Beamer Builder

## Purpose

Use `skills/K_presentation/presentation-planner.md` for this request.

## Process

Select only the relevant part of `references/methods/beamer.md`. K4 · Build the selected Beamer deck.
Preserve the requested scope and formal task outputs.
