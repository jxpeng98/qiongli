---
id: credit-taxonomy-helper
stage: H_submission
description: "Compatibility name for submission-packager (H1 CRediT statement)."
inputs:
  - type: Manuscript
    description: "Finalized manuscript with author list"
  - type: UserQuery
    description: "Author roles and contributions"
outputs:
  - type: CRediTStatement
    artifact: "submission/author_contributions_credit.md"
constraints:
  - "Use the H1 author contributions (CRediT) guidance in submission-packager"
failure_modes:
  - "Missing evidence for author contributions (CRediT)"
tools: [filesystem]
tags: [submission, CRediT, authorship, contributions, taxonomy, ICMJE]
domain_aware: false
---

# credit-taxonomy-helper

## Purpose

Use the author contributions (CRediT) section of `skills/H_submission/submission-packager.md`.

## Related Task IDs

- `H1` (author contributions (CRediT))

## Process

Follow `references/stage-H-submission.md` and the selected section of
`submission-packager`. Keep a narrow request scoped to this component. A formal
H1 run retains all required outputs and gates.

## Output Contract

- `CRediTStatement` at `RESEARCH/[topic]/submission/author_contributions_credit.md`.
