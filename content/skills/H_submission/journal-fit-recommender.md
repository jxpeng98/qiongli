---
id: journal-fit-recommender
stage: H_submission
description: "Compatibility name for submission-packager. Journal Fit Recommender."
inputs:
  - type: Manuscript
  - type: ClaimGraph
  - type: VenueAnalysis
outputs:
  - type: JournalFitRecommendation
    artifact: "submission/journal_fit_recommendation.json"
  - type: JournalFitRecommendation
    artifact: "submission/journal_fit_recommendation.md"
tools: [filesystem]
tags: [submission, journal-selection, venue-fit, manuscript-review]
domain_aware: true
---

# Journal Fit Recommender

## Purpose

Use `skills/H_submission/submission-packager.md` for this request.

## Process

Select only the relevant part of `references/stage-H-submission.md`. A5 · Adapt to a chosen venue, or H5 · Compare candidate journals for an existing draft.
Preserve the requested scope and formal task outputs.
