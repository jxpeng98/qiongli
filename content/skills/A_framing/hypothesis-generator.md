---
id: hypothesis-generator
stage: A_framing
description: "Compatibility name for question-refiner. Hypothesis Generator."
inputs:
  - type: RQSet
  - type: TheoreticalFramework
    required: false
outputs:
  - type: HypothesisSet
    artifact: "framing/hypothesis.md"
tools: [filesystem]
tags: [framing, hypothesis, propositions, mechanisms]
domain_aware: false
---

# Hypothesis Generator

## Purpose

Use `skills/A_framing/question-refiner.md` for this request.

## Process

Select only the relevant part of `references/stage-A-framing.md`. A3 or A1_5 · Explain mechanisms and rival predictions, or formulate qualitative propositions.
Preserve the requested scope and formal task outputs.
