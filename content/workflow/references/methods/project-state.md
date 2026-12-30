# Academic project continuity

Preserve locked decisions, unresolved disputes and the evidence that could
change them across sessions, revisions and handoffs.

## Runtime boundaries

This skill is not a runtime memory compactor. Keep these separate:

- `compact`: conversation/window compression
- `handoff trace`: runtime ownership and orchestration lineage
- `resume_state`: workflow checkpointing for incomplete execution steps

## Stage Refresh Matrix

Read only the matching Refresh Points entry in `references/workflow-contract.md`
for an A–F or H transition. Use current authorized outputs and prior decisions.
Check what changed and what earlier findings still hold. Never reconstruct a
decision from memory alone.

- **Current position** · Keep `context/research_state.md` aligned with
  `templates/research-state.md`. Preserve headings, paper identity, question,
  scope, stable findings, risks, priorities and source revisions.
- **Change history** · Use `templates/decision-log.md` in `context/decision_log.md`.
  Keep stable decision IDs, status, rationale, rejected alternatives,
  evidence, consequences and reopening conditions. Preserve superseded history.
  Record disagreement, the preferred interpretation, reasons and the evidence
  that would resolve it.
- **Scope** · Preserve `context/boundary_review.md`. Narrowing requires a record
  of the downstream effect. Broadening requires a new entry with triggering
  evidence, affected claims, the applicable boundaries and revisit conditions.
- **Graph** · For changed canonical records use `references/academic-graph-continuity.md`.
  Preserve narrative, IDs, exact field names, `main_question_or_thesis` and
  `contribution_claim`. The Graph stays stale until explicit project refresh
  and verification of the new revision.

## Transition or saved summary

For a high-risk transition use `references/stage-handoff-contract.md` and
`templates/stage-handoff.md`. Examples include moving from design to analysis,
synthesis to manuscript or review to rebuttal. Keep unresolved assumptions
and source dependencies visible to the next researcher.

Only for a requested stage close or retention review, follow
`references/stage-consolidation.md` and `templates/stage-summary.md`.
Preserve version history, sources and coverage. A summary is no substitute for
evidence. File selection and deletion remain user-only. Never execute cleanup
or delegate it.

### Formal outputs

- `ResearchStateSnapshot`: write `RESEARCH/[topic]/context/research_state.md`.
- `ResearchDecisionLog`: write `RESEARCH/[topic]/context/decision_log.md`.
- `StageHandoff`: write `RESEARCH/[topic]/context/stage_handoff.md` when crossing high-risk stage boundaries.
- `StageSummary`: for a requested saved close, create
  `RESEARCH/[topic]/context/stage_summaries/[summary_id].md`; never replace a prior
  summary or erase source files. A chat-only overview needs no new artifact.
