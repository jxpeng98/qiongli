---
id: similarity-checker
stage: J_proofread
description: "Compatibility name for final-proofreader. Similarity Checker."
inputs:
  - type: HumanizedManuscript
outputs:
  - type: SimilarityReport
    artifact: "proofread/similarity_report.md"
tools: [filesystem]
tags: [proofread, similarity, plagiarism, originality, paraphrase]
domain_aware: false
---

# Similarity Checker

## Purpose

Use `skills/J_proofread/final-proofreader.md` for this request.

## Process

Select only the relevant part of `references/stage-J-proofread.md`. J3 · Compare available sources or J4 · Check grammar, terms and cross-references.
Preserve the requested scope and formal task outputs.
