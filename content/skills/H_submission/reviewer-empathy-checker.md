---
id: reviewer-empathy-checker
stage: H_submission
description: "Neutralize defensiveness in reviewer responses and ensure each concern is addressed with exact precision."
inputs:
  - type: ResponseToReviewers
    description: "Draft response to reviewers"
outputs:
  - type: EmpathyCheck
    artifact: "revision/reviewer_empathy_check.md"
constraints:
  - "Must flag defensive language"
  - "Must verify each response directly addresses the reviewer's concern"
  - "Must check the location of each claimed change"
failure_modes:
  - "Cultural tone differences not accounted for"
  - "Over-correction making responses seem obsequious"
  - "Flagging appropriate assertiveness as defensiveness"
tools: [filesystem]
tags: [submission, rebuttal, empathy, tone, reviewer-response]
domain_aware: false
---

# Reviewer Empathy Checker Skill

## Purpose

Check an existing reply for completeness, accuracy and respectful disagreement
under H2_5 in `references/stage-H-submission.md`.

## Related Task IDs

- `H2_5` reviewer response check

## When to Use

Review a draft or selected response. Use `rebuttal-assistant` for H2 drafting.

## Inputs

Compare the response with the available comments, response matrix and revised
manuscript from the same round. With a reply alone, assess wording and mark
coverage and change locations unverified.

## Process

- Reuse the H2 point IDs. Does each answer acknowledge the actual concern,
  describe the change or justify retaining the text, and point to evidence?
  Verify claimed changes at the cited locations. Mark omissions and mismatches.
- Check answers to different reviewers for conflicting commitments, repeated
  unresolved concerns and promises presented as completed actions.
- Flag dismissive phrasing in context. For example, replace “the reviewer
  misunderstood” with a direct explanation of the distinction. Keep supported
  disagreement and the author's voice. Suggest only the needed correction.

## Output Contract

- `EmpathyCheck` at `RESEARCH/[topic]/revision/reviewer_empathy_check.md`.
- Record scope and findings by point ID, excerpt, issue, evidence or location,
  suggested wording and outstanding check. Keep the response letter intact.
- Apply `references/academic-output-rubric.md` for evidence, gaps, claim strength, the ledger and citation risk.

## Quality Bar

Reconcile the reviewed points with the source list. Separate unanswered requests
and false completion claims from stylistic suggestions. A sound reply can pass
unchanged.

## Common Pitfalls

Avoid compulsory thanks, invented page numbers and predictions of reviewer
sentiment. A courteous answer about sample size still misses a question about
identification.
