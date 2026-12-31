---
id: final-proofreader
stage: J_proofread
description: "Improve scholarly expression, diagnose a problem, check attribution or proofread the final text."
inputs:
  - type: HumanizedManuscript
  - type: SimilarityReport
outputs:
  - type: ProofreadChecklist
    artifact: "proofread/proofread_checklist.md"
tools: [filesystem]
tags: [proofread, grammar, formatting, consistency, final-polish]
domain_aware: false
---

# Edit and verify academic prose

## Purpose

Improve scholarly expression, diagnose a problem, check attribution or proofread the final text.

## When to Use

- G4 · Log claim-strength and style issues without applying edits → `references/stage-G-compliance.md`.
- J1 · Diagnose wording or J2 · Revise expression in English or Chinese → `references/stage-J-proofread.md`.
- J3 · Compare available sources or J4 · Check grammar, terms and cross-references → `references/stage-J-proofread.md`.

## Inputs

Use the selected passage, author intent, style rules and any supplied comparison sources. State the coverage of a partial check.

## Process

Keep numbers, qualifications, source scope, author voice and disclosures. A diagnosis returns findings. Rewrite only the requested text.

For tone, expression or a meaning comparison use `references/scholarly-voice.md`.
Apply `references/writing-styles.md` for requested styles. Compare original and
edited claims, numbers, citations and scope. Repair only concrete drift in a
comparison, without restarting the style edit.

## Output Contract

Return the requested diagnosis, revision or checklist. Mark ambiguous scientific changes for the author.

## Quality Bar

Compare edited wording to the source. Attribute overlap to specific passages and report what could not be compared.
Apply `references/academic-output-rubric.md`.

## Common Pitfalls

Word choice cannot identify the author. Never invent detector or similarity scores or optimize for evasion.
