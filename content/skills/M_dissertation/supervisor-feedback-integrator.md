---
id: supervisor-feedback-integrator
stage: M_dissertation
description: "Compatibility name for dissertation-planner. Supervisor Feedback Integrator."
inputs:
  - type: DissertationChapterMap
  - type: ReviewComments
outputs:
  - type: RevisionPlan
    artifact: "dissertation/revision_plan.md"
  - type: DissertationFeedbackLog
    artifact: "dissertation/supervisor_feedback_log.md"
tools: [filesystem]
tags: [dissertation, supervisor-feedback, revision, feedback-log]
domain_aware: true
---

# Supervisor Feedback Integrator

## Purpose

Use `skills/M_dissertation/dissertation-planner.md` for this request.

## Process

Select only the relevant part of `references/stage-M-dissertation.md`. M4, M6 or M7 · Resolve feedback, assess readiness or prepare a defense.
Preserve the requested scope and formal task outputs.
