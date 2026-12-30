---
id: rebuttal-assistant
stage: H_submission
description: "Compatibility name for peer-review-simulation. Rebuttal Assistant."
inputs:
  - type: ReviewerComments
  - type: Manuscript
outputs:
  - type: ResponseMatrix
    artifact: "revision/response_matrix.md"
  - type: ResponseLetter
    artifact: "revision/response_letter.md"
tools: [filesystem]
tags: [submission, rebuttal, revision, reviewer-response, R&R]
domain_aware: false
---

# Rebuttal Assistant

## Purpose

Use `skills/H_submission/peer-review-simulation.md` for this request.

## Process

Select only the relevant part of `references/methods/revision.md`. H2 · Draft point-by-point replies, or H2_5 · Check an existing reply without rewriting it. For formal tasks keep `references/stage-H-submission.md`.
Preserve the requested scope and formal task outputs.
