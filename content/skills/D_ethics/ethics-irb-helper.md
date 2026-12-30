---
id: ethics-irb-helper
stage: D_ethics
description: "Determine what proposed collection, reuse, disclosure or sharing is supported by the actual approvals."
inputs:
  - type: DesignSpec
outputs:
  - type: EthicsPackage
    artifact: "ethics_irb.md"
tools: [filesystem]
tags: [ethics, IRB, consent, privacy, GDPR, compliance, human-subjects]
domain_aware: false
---

# Review ethics and data use

## Purpose

Determine what proposed collection, reuse, disclosure or sharing is supported by the actual approvals.

## When to Use

- D1 · Plan recruitment, risk mitigation, consent and the review submission → `references/stage-D-ethics.md`.
- D2 · Draft supported ethics, availability and conflict statements → `references/stage-D-ethics.md`.
- D3 · Check linkage and disclosure risks before sharing → `references/methods/privacy.md`.

## Inputs

Consult the study plan, applicable consent, access decisions, institutional rules and requested use. Avoid copying identifiers.

## Process

Compare intended use with authorized use. Continue permitted planning while the affected collection, access or release remains pending.

## Output Contract

Separate the proposed safeguards from verified approvals and outstanding decisions.
For formal outputs follow the selected row in `references/task-routes.md`.

## Quality Bar

Show the controlling source, permitted actions and unresolved conditions. Record actual approvals separately from drafts.
Apply `references/academic-output-rubric.md`.

## Common Pitfalls

Neither a template nor removal of names establishes permission or anonymity.
