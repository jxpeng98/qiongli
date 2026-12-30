---
id: prereg-writer
stage: C_design
description: "Compatibility name for study-designer. Pre-registration Writer."
inputs:
  - type: DesignSpec
  - type: AnalysisPlan
  - type: HypothesisSet
outputs:
  - type: Preregistration
    artifact: "preregistration.md"
tools: [filesystem]
tags: [design, preregistration, OSF, AsPredicted, transparency]
domain_aware: true
---

# Pre-registration Writer

## Purpose

Use `skills/C_design/study-designer.md` for this request.

## Related Task IDs

- `C5`

## Process

Select only the relevant part of `references/methods/protocol.md`. C4 data management or C5 preregistration · Document governance, prior inspection and changes. For formal tasks keep `references/stage-C-design.md`.
Preserve the requested scope and formal task outputs.
