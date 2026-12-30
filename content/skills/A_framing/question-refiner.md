---
id: question-refiner
stage: A_framing
description: "Turn an idea or an apparent gap into a question whose answer would change a decision or explanation."
inputs:
  - type: UserQuery
outputs:
  - type: RQSet
    artifact: "framing/research_question.md"
tools: [filesystem]
tags: [framing, research-question, PICO, PEO, SPIDER, FINER]
domain_aware: false
---

# Frame a research question

## Purpose

Turn an idea or an apparent gap into a question whose answer would change a decision or explanation.

## When to Use

- Unsettled goal, evidence threshold or change of scope · Academic Idea Funnel and context/idea_funnel.md → `references/methods/research-boundaries.md`.
- A1 · Refine a question, choose an appropriate framing and test feasibility → `references/stage-A-framing.md`.
- A4 → A2 · Test the gap against contrary work and state the supported contribution → `references/stage-A-framing.md`.
- A3 or A1_5 · Explain mechanisms and rival predictions, or formulate qualitative propositions → `references/stage-A-framing.md`.

## Inputs

Reuse the stated puzzle, population or corpus, resources, prior studies and settled scope.

## Process

When the idea is still open, ask one consequential question at a time. Once settled, carry the same boundaries into the claim, comparison and evidence test.

## Output Contract

State the question, its scope and the evidence that would distinguish the alternatives.
For formal outputs follow the selected row in `references/task-routes.md`.

## Quality Bar

The question specifies what is unknown, why it matters and what evidence could change the answer.
Apply `references/academic-output-rubric.md`.

## Common Pitfalls

A thin search cannot establish novelty. Do not force directional hypotheses onto interpretive work.
