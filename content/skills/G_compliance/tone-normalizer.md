---
id: tone-normalizer
stage: G_compliance
description: "Audit academic tone and claim strength against evidence and venue style."
inputs:
  - type: Manuscript
    description: "Draft text requiring tone normalization"
outputs:
  - type: ToneNormalization
    artifact: "compliance/tone_normalization.md"
constraints:
  - "Must assess hedges and absolute claims in context"
  - "Must preserve technical precision while improving readability"
  - "Must not strip domain-appropriate hedging"
failure_modes:
  - "Over-cutting removes necessary nuance"
  - "Domain-specific hedging conventions not respected"
  - "Author voice completely erased (reads like a machine)"
tools: [filesystem]
tags: [compliance, tone, academic-writing, editing, conciseness]
domain_aware: false
---

# Tone Normalizer Skill

## Purpose

Check how strongly the manuscript states its claims and record proposed edits
under G4 in `references/stage-G-compliance.md`.

## Related Task IDs

- `G4` tone and style compliance

## When to Use

Use G4 for a claim-strength or style audit. For an integrated revision of the
prose use J2, `human-voice-rewriter`. Avoid a second editing pass when the user
only requests a log.

## Inputs

Use the requested text, available evidence, design and venue conventions.
Limit findings to the supplied scope. Flag unsupported claims for verification.

## Process

- Compare the wording with what the source and design support. For example,
  “X prevents Y” may warrant “X was associated with less Y” for an observational
  comparison without a causal argument. Preserve the population and timeframe.
- Check absolutes, priority claims, statistical significance and stacked hedges
  in context. State an estimate and uncertainty when available. Retain separate
  qualifications about measurement, inference and generalizability.
- Apply `references/scholarly-voice.md` for clarity and continuity in the source
  language. Keep logical transitions and technical terms. Check topic sentences,
  tense, voice, acronyms and terminology against applicable conventions.

## Output Contract

- `ToneNormalization` at `RESEARCH/[topic]/compliance/tone_normalization.md`.
- Record the scope and adopted style rules, then one row per issue.

| Location | Original | Evidence or style issue | Suggested wording | Reason |
|---|---|---|---|---|

Apply `references/academic-output-rubric.md` for evidence, gaps and claim strength.

## Quality Bar

Each edit addresses a demonstrated issue. Preserve meaning, uncertainty, author
voice, numbers and citation scope. Flag substantive changes for review. Report
no issues when appropriate.

## Common Pitfalls

Word lists cannot identify an author. A deletion quota can erase a necessary
qualification. Replacing “significant” with “substantial” can add an unsupported
claim about magnitude.
