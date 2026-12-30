---
id: venue-analyzer
stage: A_framing
description: "Compatibility name for submission-packager. Venue Analyzer."
inputs:
  - type: UserQuery
  - type: RQSet
outputs:
  - type: VenueAnalysis
    artifact: "framing/venue_analysis.md"
tools: [filesystem, scholarly-search]
tags: [framing, venue, journal-selection, formatting]
domain_aware: true
---

# Venue Analyzer

## Purpose

Use `skills/H_submission/submission-packager.md` for this request.

## Process

Select only the relevant part of `references/stage-H-submission.md`. A5 · Adapt to a chosen venue, or H5 · Compare candidate journals for an existing draft. Apply `references/stage-H-submission.md` to the chosen venue.
Preserve the requested scope and formal task outputs.
