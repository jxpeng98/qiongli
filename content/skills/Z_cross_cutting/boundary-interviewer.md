---
id: boundary-interviewer
stage: Z_cross_cutting
description: "Compatibility name for question-refiner. Boundary Interviewer."
inputs:
  - type: UserQuery
  - type: AnyArtifact
outputs:
  - type: AcademicIdeaFunnel
    artifact: "context/idea_funnel.md"
  - type: BoundaryReview
    artifact: "context/boundary_review.md"
tools: [filesystem]
tags: [cross-cutting, boundary, grill-me, academic-judgment, claim-strength, evidence-threshold, validity, generalizability, venue-fit, handoff]
domain_aware: true
---

# Boundary Interviewer

## Purpose

Use `skills/A_framing/question-refiner.md` for this request.

## Process

Select only the relevant part of `references/methods/research-boundaries.md`. Unsettled goal, evidence threshold or change of scope · Academic Idea Funnel and context/idea_funnel.md.
Preserve the requested scope and formal task outputs.
