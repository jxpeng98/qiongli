---
id: code-review
stage: I_code
description: "Compatibility name for reproducibility-auditor. Code Review."
inputs:
  - type: AnalysisCode
  - type: DomainProfile
    required: false
outputs:
  - type: CodeReview
    artifact: "code/code_review.md"
tools: [filesystem]
tags: [code, review, security, statistical-validity, domain-checklist]
domain_aware: true
---

# Code Review

## Purpose

Use `skills/I_code/reproducibility-auditor.md` for this request.

## Process

For I8, use `references/methods/code-review.md` for this operation.
Preserve the requested scope and formal task outputs.
