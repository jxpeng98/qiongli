---
id: reporting-checker
stage: G_compliance
description: "Audit a draft against the applicable reporting standard or trace a claim across sections."
inputs:
  - type: Manuscript
  - type: DesignSpec
outputs:
  - type: ReportingChecklist
    artifact: "reporting_checklist.md"
tools: [filesystem, reporting-guidelines]
tags: [compliance, reporting, CONSORT, STROBE, COREQ, SRQR, TRIPOD, guidelines]
domain_aware: true
---

# Check reporting and consistency

## Purpose

Audit a draft against the applicable reporting standard or trace a claim across sections.

## When to Use

- G1 or G3 · Choose the checklist or reconcile claims, numbers and source locations → `references/stage-G-compliance.md`.
- G2 · Reconcile PRISMA records, reports, studies and exclusions → `references/stage-G-compliance.md`.

## Inputs

Use the actual design, manuscript version, current checklist and extensions, or the supplied edition with limits.

## Process

Map each applicable item to a location. Distinguish incomplete reporting, an absent procedure and an unverified detail.

For formal Q3, use `standards/quality-gate-contract.yaml`. Record `q3_reporting_completeness` in `quality-gate-report.md` under `semantic_checks`. Anchor the reporting checklist with structured evidence. Each `evidence_refs` item needs `artifact`, `anchor` and `supports`. Missing required evidence blocks the gate.

## Output Contract

List each gap, its manuscript location and the smallest correction or evidence needed.
For formal outputs follow the selected row in `references/task-routes.md`.

## Quality Bar

Name the edition and report met, partial, missing, unclear or inapplicable items with evidence and the smallest repair.
Apply `references/academic-output-rubric.md`.

## Common Pitfalls

A complete checklist cannot establish ethics approval, sound inference or publication readiness.
