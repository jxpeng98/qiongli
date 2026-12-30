---
id: stats-engine
stage: I_code
description: "Compatibility name for code-builder. Stats Engine."
inputs:
  - type: AnalysisPlan
  - type: DomainProfile
    required: false
outputs:
  - type: StatsReport
    artifact: "analysis/stats_report.md"
tools: [filesystem, stats-engine, code-runtime]
tags: [code, statistics, modeling, hypothesis-testing, diagnostics]
domain_aware: true
---

# Stats Engine

## Purpose

Use `skills/I_code/code-builder.md` for this request.

## Process

Select only the relevant part of `references/methods/statistics.md`. Estimate a model and check assumptions, uncertainty and sensitivity.
Preserve the requested scope and formal task outputs.

## Quality Bar

Check estimates, uncertainty and model diagnostics against the analysis plan.

## Common Pitfalls

Do not infer the estimand or independence structure from a software default.
