---
description: "Prepare submission checklists, a cover letter, and the required statements."
---

# Submission Preparation

Assemble a submission-ready package for a target venue.

Canonical Task ID:
- `H1` submission package

## Target

$ARGUMENTS

## Workflow

Follow `references/stage-H-submission.md` for applicable venue requirements,
source verification, author confirmations and formal write boundaries. This workflow
packages files; a request only to adapt to a chosen target uses A5, while a request
to recommend venues from a draft uses H5. Do not launch H1 for either by default.

Reuse the selected `RESEARCH/[topic]/` folder. Ask for a destination only when
saving is requested and none is known. A narrow answer can stay in chat.
Persist formal H1 files through the existing preview/approval/CAS owner.
Mark nonapplicable items with reasons and unresolved items as pending.

### Step 1: Collect Submission Requirements

Reuse the manuscript, target, article type and submission stage. Verify applicable
official instructions and exceptions; record source URLs/titles and checked dates
in the submission checklist. Ask only for missing facts that change the package,
such as author approval or data access status. Do not ask the user to reconstruct
public requirements that can be checked with available authorized tools.

### Academic Boundary Review Trigger (MVP)

Use `references/methods/research-boundaries.md` before submission or rebuttal work when unresolved boundaries remain around journal fit, submission readiness, missing statements, data/code availability, authorship declarations, reviewer-sensitive weaknesses, impossible reviewer requests, response commitments, claim strength, or evidence threshold.

The boundary pass must ask one academic question at a time. The answer must state which submission or revision artifact changes, what promise can truthfully be made, and whether the decision belongs in `context/decision_log.md` or `context/stage_handoff.md`.

### Step 2: Reporting Compliance Check

Use **reporting-checker** for the applicable design and formal Q3 gate:
- `RESEARCH/[topic]/reporting_checklist.md` (G1 in `templates/reporting-checklist.md`)

If this is a systematic review, apply the applicable checks in `references/stage-G-compliance.md`.

### Step 3: Package Submission Artifacts

Use **submission-packager** for the requested file or the full H1 set below.
Choose the section for that output only. Paths are relative to `RESEARCH/[topic]/`.

| Form | Separate project files |
|---|---|
| `templates/cover-letter.md` | `submission/cover_letter.md` |
| `templates/submission-checklist.md` | `submission/submission_checklist.md`, `submission/title_page.md`, `submission/highlights.md`, `submission/suggested_reviewers.md`, `submission/supplementary_inventory.md` |
| `templates/disclosures.md` | `submission/author_contributions_credit.md`, `submission/funding_statement.md`, `submission/coi_statement.md`, `submission/ai_disclosure.md` |
| `templates/data-availability.md` | `submission/data_availability.md` |
