---
id: rebuttal-assistant
stage: H_submission
description: "Convert reviewer comments into an actionable revision plan, point-by-point response matrix, and formal response letter."
inputs:
  - type: ReviewerComments
    description: "Editor decision letter and reviewer reports"
  - type: Manuscript
    description: "Original submitted manuscript"
outputs:
  - type: ResponseMatrix
    artifact: "revision/response_matrix.md"
  - type: ResponseLetter
    artifact: "revision/response_letter.md"
constraints:
  - "Must address every single reviewer point — no silent ignoring"
  - "Must distinguish criticism from suggestion from optional comment"
  - "Must maintain respectful, constructive tone even for hostile reviews"
failure_modes:
  - "Dismissive responses that antagonize reviewers"
  - "Over-promising changes that cannot be delivered"
  - "Missing implicit concerns behind explicit questions"
tools: [filesystem]
tags: [submission, rebuttal, revision, reviewer-response, R&R]
domain_aware: false
---

# Rebuttal Assistant Skill

## Purpose

Draft a response to the actual editor and reviewer comments. Follow H2 in
`references/stage-H-submission.md` for traceability and revision boundaries.

## Related Task IDs

- `H2` revision matrix and response letter

## When to Use

Prepare a revision or answer a selected comment. For a check of an existing
reply, use `reviewer-empathy-checker` (H2_5).

## Inputs

Use the decision letter, reports, submitted version and available revisions.
Reuse supplied excerpts. Missing comments or drafts limit the coverage claim.

## Process

1. In `templates/rebuttal-response-matrix.md`, split compound requests. Keep
   round, reviewer and point IDs, exact source text, concern and priority. Use
   editor instructions to resolve priorities. Polite phrasing alone cannot
   establish that a request is optional.
2. Choose accept, partial or disagree for each point. Give the rationale and
   evidence, proposed or completed action, location and status. If two reviewers
   disagree, explain the chosen resolution to both. A request for another model
   does not itself authorize new analysis.
3. Use `templates/rebuttal-letter.md` to summarize verified revisions, then
   respond point by point. Quote accurately. Explain a justified non-change
   directly. Replace template promises with the observed status.
4. Check the matrix against every report, the response letter and the matching
   clean or tracked version. Flag outstanding changes and unverifiable locations.

## Output Contract

- `ResponseMatrix` at `RESEARCH/[topic]/revision/response_matrix.md`.
- `ResponseLetter` at `RESEARCH/[topic]/revision/response_letter.md`.
- Keep `revision/revision_plan.md` optional.
- Apply `references/academic-output-rubric.md` for evidence, gaps, claim strength, the ledger and citation risk.

## Quality Bar

Each point has a direct answer, a verifiable change or supported reason to retain
the text, and an honest status. Unresolved work stays visible in the draft.

## Common Pitfalls

Do not infer a hidden demand, promise an unperformed change, or present a
retrospective check as prespecified. A draft never sends a reply.
