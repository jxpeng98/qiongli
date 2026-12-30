---
id: peer-review-simulation
stage: H_submission
description: "Critique a manuscript, decide whether a weakness blocks a claim or answer actual reviewer comments."
inputs:
  - type: Manuscript
outputs:
  - type: PeerReviewSimulation
    artifact: "revision/peer_review_simulation.md"
tools: [filesystem]
tags: [submission, peer-review, simulation, multi-persona, red-team]
domain_aware: false
---

# Review and respond to reviewers

## Purpose

Critique a manuscript, decide whether a weakness blocks a claim or answer actual reviewer comments.

## When to Use

- H3 · Produce a bounded referee-style assessment → `references/methods/referee-review.md`.
- H4 · Triage threats, examine limitations and decide which claims still stand → `references/methods/manuscript-risks.md`.
- H2 · Draft point-by-point replies, or H2_5 · Check an existing reply without rewriting it → `references/methods/revision.md`.

## Inputs

Use the relevant version, requested review scope and available sources. For a response, use the actual editor letter and reviewer reports.

## Process

Separate simulated criticism from received comments and independent review. Address the specific concern and distinguish proposed repairs from completed changes.

Use `references/stage-H-submission.md` for review evidence and version boundaries.

## Output Contract

Tie each finding or reply to evidence, a proposed or completed action, and a location when available.
For formal outputs follow the selected row in `references/task-routes.md`.

## Quality Bar

Each criticism has a source location, consequence and proportionate remedy. Every reply can be checked against the current draft.
Apply `references/academic-output-rubric.md`.

## Common Pitfalls

Never manufacture a review, claim a simulated second opinion is independent, or promise unperformed work.
