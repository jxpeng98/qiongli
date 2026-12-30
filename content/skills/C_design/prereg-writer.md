---
id: prereg-writer
stage: C_design
description: "Compatibility name for study-designer (C5 preregistration)."
inputs:
  - type: DesignSpec
    description: "Complete study design"
  - type: AnalysisPlan
    description: "Pre-specified analysis plan"
  - type: HypothesisSet
    description: "Testable hypotheses"
outputs:
  - type: Preregistration
    artifact: "preregistration.md"
constraints:
  - "Use the C5 preregistration guidance in study-designer"
failure_modes:
  - "Missing evidence for preregistration"
tools: [filesystem]
tags: [design, preregistration, OSF, AsPredicted, transparency]
domain_aware: true
---

# prereg-writer

## Purpose

Use the preregistration section of `skills/C_design/study-designer.md`.

## Related Task IDs

- `C5` (preregistration)

## Process

Follow `references/stage-C-design.md` and the selected section of
`study-designer`. Keep a narrow request scoped to this component. A formal
C5 run retains all required outputs and gates.

## Output Contract

- `Preregistration` at `RESEARCH/[topic]/preregistration.md`.
