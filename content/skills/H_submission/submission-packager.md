---
id: submission-packager
stage: H_submission
description: "Assess fit or prepare the requested files for the confirmed venue and submission stage."
inputs:
  - type: Manuscript
  - type: VenueAnalysis
    required: false
outputs:
  - type: SubmissionChecklist
    artifact: "submission/submission_checklist.md"
  - type: TitlePage
    artifact: "submission/title_page.md"
  - type: Highlights
    artifact: "submission/highlights.md"
  - type: SuggestedReviewers
    artifact: "submission/suggested_reviewers.md"
  - type: CRediTStatement
    artifact: "submission/author_contributions_credit.md"
  - type: FundingStatement
    artifact: "submission/funding_statement.md"
  - type: CoiStatement
    artifact: "submission/coi_statement.md"
  - type: DataAvailability
    artifact: "submission/data_availability.md"
  - type: AiDisclosure
    artifact: "submission/ai_disclosure.md"
  - type: SupplementaryInventory
    artifact: "submission/supplementary_inventory.md"
  - type: SubmissionPackage
    artifact: "submission/cover_letter.md"
tools: [filesystem, submission-kit]
tags: [submission, cover-letter, checklist, disclosures, supplementary]
domain_aware: true
---

# Select a venue and prepare submission

## Purpose

Assess fit or prepare the requested files for the confirmed venue and submission stage.

## When to Use

- A5 · Adapt to a chosen venue, or H5 · Compare candidate journals for an existing draft → `references/stage-H-submission.md`.
- H1 · Prepare the package or only an author contribution statement (CRediT) → `references/stage-H-submission.md`.

## Inputs

Use the actual manuscript, target or candidate set, author facts and current article-type instructions.

## Process

A5 starts with a target. H5 starts with a draft. For H1, check current requirements before making declarations and retain unresolved approvals.

Preserve venue-specific requirements and declarations under `references/stage-H-submission.md`.

## Output Contract

Give a justified venue decision or the requested submission materials. Flag unverified requirements.
For formal outputs follow the selected row in `references/task-routes.md`.

## Quality Bar

Document source dates and applicability. Distinguish prepared files, verified checks and outstanding portal actions.
Apply `references/academic-output-rubric.md`.

## Common Pitfalls

Do not infer coauthor consent, recommend by reputation alone, submit a paper or contact reviewers.
