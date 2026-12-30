---
id: model-collaborator
stage: Z_cross_cutting
description: "Obtain an authorized independent assessment or coordinate a bounded research handoff."
inputs:
  - type: TaskPacket
outputs:
  - type: CollaborationTrace
    artifact: "logs/model_collab_trace.md"
tools: [filesystem]
tags: [cross-cutting, multi-agent, collaboration, independent-review]
domain_aware: false
---

# Arrange independent review

## Purpose

Obtain an authorized independent assessment or coordinate a bounded research handoff.

## When to Use

- Required independent review or delegation · Check authorization, isolate inputs, dispatch and reconcile actual results → `references/methods/independent-review.md`.

## Inputs

Use the requested reviewers, current source revision, scope, permitted evidence and available tools. Preserve configured models.

## Process

Check whether independence is requested or required. A simulated lens or sequential role is self-review. Require actual dispatch and a returned result before crediting another reviewer.

Only for an authorized external CLI review use `references/methods/external-review.md` after the handoff checks. Respect provider permissions, isolation and review of proposed changes.

## Output Contract

Report actual reviewer coverage and disagreements. Identify missing assignments or results.
For formal outputs follow the selected row in `references/task-routes.md`.

## Quality Bar

Verify reviewer identity, evidence bindings, task coverage and disagreements. The coordinator retains approval and write responsibility.
Apply `references/academic-output-rubric.md`.

## Common Pitfalls

An unavailable reviewer leaves the requirement pending. A prepared packet or process exit alone does not satisfy it.
