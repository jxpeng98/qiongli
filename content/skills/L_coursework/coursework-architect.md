---
id: coursework-architect
stage: L_coursework
description: "Help the learner interpret an assignment, plan a response or check their draft against the actual rubric."
inputs:
  - type: AssignmentBrief
  - type: RubricMap
  - type: LearningOutcomeMap
outputs:
  - type: CitationPlan
    artifact: "coursework/citation_plan.md"
  - type: CourseworkOutline
    artifact: "coursework/outline.md"
  - type: CourseworkClaimEvidencePlan
    artifact: "coursework/claim_evidence_plan.md"
tools: [filesystem]
tags: [coursework, outline, claim-evidence, citation-plan, structure]
domain_aware: true
---

# Plan and revise coursework

## Purpose

Help the learner interpret an assignment, plan a response or check their draft against the actual rubric.

## When to Use

- L1–L2 · Interpret the brief or map grading criteria and learning outcomes → `references/stage-L-coursework.md`.
- L3–L7 · Plan evidence, support permitted drafting, check a revision or review submission readiness → `references/stage-L-coursework.md`.

## Inputs

Use the brief, learning outcomes, rubric, permitted assistance and student material. For assessed exams and quizzes provide conceptual support only.

## Process

Connect each requested criterion with a section, evidence and outstanding gap. Ask for missing personal experience instead of composing it.

## Output Contract

Connect the requested outline or revision to the supplied criteria and the student’s own material.
For formal outputs follow the selected row in `references/task-routes.md`.

## Quality Bar

Show what the draft demonstrates, what is missing and how the student can improve it. Respect source and attribution requirements.
Apply `references/academic-output-rubric.md`.

## Common Pitfalls

Never invent marks, criteria, experiences or institutional permission.
