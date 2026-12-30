---
id: academic-context-maintainer
stage: Z_cross_cutting
description: "Restore a project decision, hand off work or consolidate an explicitly completed stage."
inputs:
  - type: TaskPacket
  - type: AnyArtifact
outputs:
  - type: ResearchStateSnapshot
    artifact: "context/research_state.md"
  - type: ResearchDecisionLog
    artifact: "context/decision_log.md"
  - type: StageSummary
    artifact: "context/stage_summaries/[summary_id].md"
tools: [filesystem]
tags: [cross-cutting, context, continuity, state-tracking, decision-log, handoff]
domain_aware: true
---

# Resume or hand off a project

## Purpose

Restore a project decision, hand off work or consolidate an explicitly completed stage.

## When to Use

- Resume or update research decisions → `references/methods/project-state.md`.
- Prepare a transition → `references/stage-handoff-contract.md`.
- Save a versioned summary or review file retention → `references/stage-consolidation.md`.
- Inspect or repair source relationships → `references/academic-graph-continuity.md`.

## Inputs

Use the authorized project revision, current evidence, decision log, open issues and last verified handoff.

## Process

Compare current sources with the saved state. Preserve stable IDs, earlier decisions, dissent and evidence changes. Reopen only dependent claims.

Do not broaden locked boundaries from `context/boundary_review.md`. Preserve `context/research_state.md`, `context/decision_log.md`, `context/stage_handoff.md`, `contribution_claim`, Decision ID, Cluster ID and Claim ID. For project refresh or `qiongli_project_graph_snapshot` follow `references/academic-graph-continuity.md`.

## Output Contract

Record the current decision, unresolved disputes, evidence locators and the next action for the recipient.
For formal outputs follow the selected row in `references/task-routes.md`.

## Quality Bar

Separate supported facts, proposed changes, saved state and pending checks. Record the next decision and its trigger.
Apply `references/academic-output-rubric.md`.

## Common Pitfalls

Never treat a summary, stale graph edge or chat memory as new evidence or permission to write.
