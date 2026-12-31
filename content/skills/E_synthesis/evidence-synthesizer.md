---
id: evidence-synthesizer
stage: E_synthesis
description: "Decide which bodies of evidence can be combined, how and with what certainty."
inputs:
  - type: ExtractionTable
  - type: QualityTable
outputs:
  - type: EvidenceTable
    artifact: "synthesis.md"
  - type: SynthesisMatrix
    artifact: "synthesis_matrix.md"
tools: [filesystem, stats-engine]
tags: [synthesis, meta-analysis, narrative, evidence-table, PRISMA]
domain_aware: false
---

# Synthesize evidence

## Purpose

Decide which bodies of evidence can be combined, how and with what certainty.

## When to Use

- E1, E3 or E5 · Choose a synthesis, pool compatible estimates or integrate findings → `references/stage-E-synthesis.md`.
- E2 or E3_5 · Calculate effects or examine missing results and sensitivity → `references/stage-E-synthesis.md`.
- E4 or appraisal · Assess bias, certainty and limitations for each outcome → `references/stage-E-synthesis.md`.
- E5 · Build an auditable thematic codebook from actual excerpts → `references/stage-E-synthesis.md`.

## Inputs

Start from eligible records, extraction anchors, comparison definitions, study dependencies and protocol.

## Process

Keep incompatible estimates separate. Preserve within-study dependence and negative cases. Distinguish study-level risk of bias from certainty in the synthesis.

For consequential synthesis decisions use the evidence checks in `references/stage-E-synthesis.md`.

Use **Carry source identities into substantive synthesis** in
`references/stage-E-synthesis.md`. For changed inputs, follow **Re-review after
a source change** in `references/evidence-verification.md` through the affected
prose, preserving prior claims and reviews.

## Output Contract

Link each conclusion to contributing studies or excerpts, uncertainty and counterevidence.

## Quality Bar

Each synthesis claim identifies its contributors, uncertainty, disagreements and the limits of combining them.
Apply `references/academic-output-rubric.md`.

## Common Pitfalls

Do not count significance votes, turn missing studies into zero effects, or assume pooling is justified.
