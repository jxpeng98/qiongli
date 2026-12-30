---
id: credit-taxonomy-helper
stage: H_submission
description: "Compatibility name for submission-packager. CRediT Taxonomy Helper."
inputs:
  - type: Manuscript
  - type: UserQuery
outputs:
  - type: CRediTStatement
    artifact: "submission/author_contributions_credit.md"
tools: [filesystem]
tags: [submission, CRediT, authorship, contributions, taxonomy, ICMJE]
domain_aware: false
---

# CRediT Taxonomy Helper

## Purpose

Use `skills/H_submission/submission-packager.md` for this request.

## Related Task IDs

- `H1`

## Process

Select only the relevant part of `references/stage-H-submission.md`. H1 · Prepare the package or only an author contribution statement (CRediT).
Preserve the requested scope and formal task outputs.
