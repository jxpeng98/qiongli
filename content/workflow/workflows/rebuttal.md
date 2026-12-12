---
description: "Turn reviewer comments into a revision plan, response matrix, and response letter."
---

# Rebuttal / Revision Response

See `references/stage-H-submission.md`.

Turn reviews into a structured revision and response package.

Canonical Task ID:
- `H2` rebuttal package

## Project

$ARGUMENTS

## Workflow

Reuse project context. Confirm the destination before saving if unclear.

### Step 1: Collect Reviews

Ask the user to provide:
- Editor letter (if any)
- Reviewer comments (R1/R2/…)
- Any constraints (no new data? timeline? must keep word count?)

### Step 2: Generate Rebuttal Package

Use **rebuttal-assistant** to produce:
- `RESEARCH/[topic]/revision/response_matrix.md` (use `templates/rebuttal-response-matrix.md`)
- `RESEARCH/[topic]/revision/response_letter.md` (use `templates/rebuttal-letter.md`)
- Optional `RESEARCH/[topic]/revision/revision_plan.md`

Begin rebuttal drafting now.
