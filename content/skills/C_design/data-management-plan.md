---
id: data-management-plan
stage: C_design
description: "Compatibility name for study-designer (C4 data management)."
inputs:
  - type: DesignSpec
    description: "Study design with data types and volumes"
  - type: EthicsPackage
    description: "Ethics requirements constraining data handling"
    required: false
outputs:
  - type: DataManagementPlan
    artifact: "data_management_plan.md"
constraints:
  - "Use the C4 data management guidance in study-designer"
failure_modes:
  - "Missing evidence for data management"
tools: [filesystem]
tags: [design, data-management, FAIR, storage, archival]
domain_aware: false
---

# data-management-plan

## Purpose

Use the data management section of `skills/C_design/study-designer.md`.

## Related Task IDs

- `C4` (data management)

## Process

Follow `references/stage-C-design.md` and the selected section of
`study-designer`. Keep a narrow request scoped to this component. A formal
C4 run retains all required outputs and gates.

## Output Contract

- `DataManagementPlan` at `RESEARCH/[topic]/data_management_plan.md`.
