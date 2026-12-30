---
id: dissertation-readiness-checker
stage: M_dissertation
description: "Compatibility name for dissertation-planner. Dissertation Readiness Checker."
inputs:
  - type: DissertationPlan
  - type: DissertationChapterMap
outputs:
  - type: DefensePrep
    artifact: "dissertation/defense_prep.md"
  - type: DissertationReadinessReport
    artifact: "dissertation/final_readiness.md"
tools: [filesystem]
tags: [dissertation, readiness, defense, viva, final-check]
domain_aware: true
---

# Dissertation Readiness Checker

## Purpose

Use `skills/M_dissertation/dissertation-planner.md` for this request.

## Process

Select only the relevant part of `references/stage-M-dissertation.md`. M4, M6 or M7 · Resolve feedback, assess readiness or prepare a defense.
Preserve the requested scope and formal task outputs.
