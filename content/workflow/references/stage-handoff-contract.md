# Stage Handoff Contract

Stage handoffs preserve what a downstream stage inherits and what remains uncertain.

## Canonical Path

- `RESEARCH/[topic]/context/stage_handoff.md`

## Required Sections

Use the exact headings in `templates/stage-handoff.md` and preserve prior
entries. Carry consequential decisions into the existing sections.

| Section | What the recipient needs |
|---|---|
| `Completed Artifacts` | Concrete project paths, including any versioned stage summary |
| `Decision Summary` | Stable claim and decision IDs, choice and rationale |
| `Resolved Grill Decisions` | Closed questions that constrain later work |
| `Unresolved Questions` | Missing premises, or None only after checking |
| `Open Grill Issues` | Unresolved risks with persistent issue IDs |
| `Evidence Dependencies` | Anchors to current sources, results, ledger, bibliography or gap notes |
| `Assumptions Passed Forward` | Conditions the next stage must preserve or verify |
| `Risks For Next Stage` | Affected work and limits on readiness |
| `Revisit Triggers` | Evidence change, user decision, reviewer point or failed diagnostic that reopens the issue |
| `Recommended Next Tasks` | What can proceed, what must wait and the check needed to resume |

Compare inherited source revisions before reuse. Name stale downstream
artifacts and recheck affected conclusions while unrelated work continues.
For a requested saved close see `references/stage-consolidation.md`.
A handoff cannot authorize deletion. The user alone selects and removes files.

## Native Save and Resume

For a registered project with a pending, reviewable capture, the CLI supports
`project capture consolidate preview --project-id <prj_id> --capture-id <cap_id>
--stage-handoff-file <absolute-draft.md>`. Supply a new handoff entry with the
sections above, stable IDs, source anchors and explicit evidence limits. Do not
pass the whole existing handoff back as the new entry or infer its contents from
the capture summary. The native owner checks bounded UTF-8 data, not scholarly
completeness; review the actual draft before approval.

Review the returned `stageHandoffContent` and artifact deltas. The complete
result preserves existing bytes and appends a capture-marked entry. Apply through
the same `project capture consolidate apply` command with the same draft,
`--reviewed-at-unix`, `--expected-plan-digest`, and the existing academic-review
and filesystem-write approvals. These flags express actual authorization; a
Skill, file or receipt cannot supply it. A changed draft, project revision or
registered semantic input requires a fresh review. Never retry by dropping the
handoff flag or restoring stale source bytes. An already consolidated capture
cannot be reused to append a handoff; create a reviewed capture at the current
revision for genuinely new work.

After restart, read the current registered `research_state` and `stage_handoff`
through the existing revision-bound readers. Read the latest available stage
summary separately, checking its own source bytes and dependencies.
The last capture-marked handoff is the latest appended entry, not permission to
ignore earlier unresolved dependencies. A changed source reopens affected
conclusions. Non-registered sources and stage summaries still require their own
source-byte checks; native revision checks do not cover arbitrary attachments.

This save records a handoff together with ordinary capture consolidation. It
does not advance the stage, create a stage-summary document, rebuild the Graph,
or establish research-quality acceptance. The optional handoff is a CLI path;
there is no new MCP save tool. If the available Host lacks this CLI capability,
report that limitation and retain the candidate for review without bypassing the
project write owner. Saving alone never authorizes deletion.
