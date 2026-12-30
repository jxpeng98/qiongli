---
id: presentation-planner
stage: K_presentation
description: "Turn a paper into a timed argument, a slide specification or a deck in the requested format."
inputs:
  - type: Manuscript
  - type: UserQuery
outputs:
  - type: PresentationPlan
    artifact: "presentation/presentation_plan.md"
tools: [filesystem]
tags: [presentation, planning, story-arc, audience, time-management]
domain_aware: false
---

# Prepare a talk or defense

## Purpose

Turn a paper into a timed argument, a slide specification or a deck in the requested format.

## When to Use

- K1 or K2 · Plan the narrative, evidence budget and slide layouts → `references/stage-K-presentation.md`.
- K3 · Build the selected Slidev deck → `references/methods/slidev.md`.
- K4 · Build the selected Beamer deck → `references/methods/beamer.md`.

## Inputs

Use the audience, time, source figures, presentation requirements and selected build environment.

## Process

Choose the one conclusion the audience must be able to evaluate. Tie each slide to a source and keep speaker notes separate from visual content.

## Output Contract

Deliver a talk plan, slide specification or one requested deck format with source attribution.
For formal outputs follow the selected row in `references/task-routes.md`.

## Quality Bar

Check reading order, units, contrast, attribution and timing. Report rendering and build status from actual checks.
Apply `references/academic-output-rubric.md`.

## Common Pitfalls

A slide plan is not a compiled deck. Use only the chosen backend and preserve the source manuscript.
