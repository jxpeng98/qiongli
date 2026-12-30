---
id: discussion-writer
stage: F_writing
description: "Compatibility name for manuscript-architect. Discussion Writer."
inputs:
  - type: ResultsSummary
  - type: ContributionStatement
outputs:
  - type: DiscussionDraft
    artifact: "manuscript/discussion.md"
  - type: StorySpine
    artifact: "manuscript/discussion_story_spine.md"
tools: [filesystem]
tags: [writing, discussion, implications, story-spine, drafting]
domain_aware: true
---

# Discussion Writer

## Purpose

Use `skills/F_writing/manuscript-architect.md` for this request.

## Process

Select only the relevant part of `references/methods/interpretation.md`. F3 · Interpret results, effect magnitude and implications in the discussion.
Preserve the requested scope and formal task outputs.
