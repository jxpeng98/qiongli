---
id: slidev-scholarly-builder
stage: K_presentation
description: "Compatibility name for presentation-planner. Slidev Scholarly Builder."
inputs:
  - type: SlideDeckSpec
  - type: Bibliography
    required: false
  - type: FigureSpecs
    required: false
outputs:
  - type: SlidevDeck
    artifact: "presentation/slidev/"
  - type: BibTeXFile
    artifact: "presentation/slides.bib"
tools: [filesystem, code-runtime]
tags: [presentation, slidev, scholarly, markdown, citations, web]
domain_aware: false
---

# Slidev Scholarly Builder

## Purpose

Use `skills/K_presentation/presentation-planner.md` for this request.

## Process

Select only the relevant part of `references/methods/slidev.md`. K3 · Build the selected Slidev deck.
Preserve the requested scope and formal task outputs.
