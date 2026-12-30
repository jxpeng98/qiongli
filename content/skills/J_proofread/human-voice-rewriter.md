---
id: human-voice-rewriter
stage: J_proofread
description: "Compatibility name for final-proofreader. Human-Voice Rewriter."
inputs:
  - type: Manuscript
  - type: AIDetectionReport
outputs:
  - type: HumanizedManuscript
    artifact: "proofread/humanized_manuscript.md"
tools: [filesystem]
tags: [proofread, humanization, rewriting, voice, style]
domain_aware: false
---

# Human-Voice Rewriter

## Purpose

Use `skills/J_proofread/final-proofreader.md` for this request.

## Process

Select only the relevant part of `references/stage-J-proofread.md`. J1 · Diagnose wording or J2 · Revise expression in English or Chinese.
Preserve the requested scope and formal task outputs.
