---
id: dissertation-planner
stage: M_dissertation
description: "Plan a dissertation or help resolve a chapter, supervisory comment, milestone or defense question."
inputs:
  - type: AssignmentBrief
  - type: RQSet
outputs:
  - type: MilestonePlan
    artifact: "dissertation/milestone_plan.md"
  - type: DissertationPlan
    artifact: "dissertation/dissertation_plan.md"
tools: [filesystem]
tags: [dissertation, thesis, capstone, planning, milestones]
domain_aware: true
---

# Manage a thesis or dissertation

## Purpose

Plan a dissertation or help resolve a chapter, supervisory comment, milestone or defense question.

## When to Use

- M1–M3 or M5 · Plan milestones, chapter structure or an individual chapter → `references/stage-M-dissertation.md`.
- M4, M6 or M7 · Resolve feedback, assess readiness or prepare a defense → `references/stage-M-dissertation.md`.

## Inputs

Use degree requirements, chapter status, approved proposal, source evidence and actual supervisor feedback.

## Process

Map the question to the affected chapters and dependencies. Carry unresolved changes into the plan. A local edit does not reopen the whole dissertation.

## Output Contract

Identify the affected chapters, dependencies and next decision. Separate requested changes from verified completion.
For formal outputs follow the selected row in `references/task-routes.md`.

## Quality Bar

Show the decision, affected claim, responsible action, evidence needed and next milestone. Preserve original feedback and completion status.
Apply `references/academic-output-rubric.md`.

## Common Pitfalls

Do not assume supervisor approval, prescribe a universal chapter count or declare readiness without the required evidence.
