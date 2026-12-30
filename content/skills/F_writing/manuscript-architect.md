---
id: manuscript-architect
stage: F_writing
description: "Draft only the requested research output, from a proposal to a section or whole manuscript."
inputs:
  - type: RQSet
  - type: EvidenceTable
  - type: DesignSpec
    required: false
outputs:
  - type: ManuscriptOutline
    artifact: "manuscript/outline.md"
  - type: Manuscript
    artifact: "manuscript/manuscript.md"
  - type: ClaimGraph
    artifact: "manuscript/claims_evidence_map.md"
  - type: FiguresTablesPlan
    artifact: "manuscript/figures_tables_plan.md"
tools: [filesystem]
tags: [writing, manuscript, outline, drafting, claim-evidence]
domain_aware: true
---

# Write a paper or proposal

## Purpose

Draft only the requested research output, from a proposal to a section or whole manuscript.

## When to Use

- Research proposal or opening report (开题报告) · Specify feasible future work → `references/stage-F-writing.md`.
- B4, F1, F2 or F4 · Outline, write related work or another section, or map claims → `references/stage-F-writing.md`.
- F3 · Interpret results, effect magnitude and implications in the discussion → `references/methods/interpretation.md`.
- F5 · Plan tables or figures and check underlying quantities → `references/stage-F-writing.md`.
- G3 · Check each claim against methods, results and evidence across sections → `references/stage-G-compliance.md`.
- F6 · Align title, abstract and keywords with verified results → `references/stage-F-writing.md`.

## Inputs

Use the audience, requested section, evidence anchors, approved analysis and venue constraints. Distinguish planned work from completed results.

## Process

Follow the Writing Harness Contract in `references/stage-F-writing.md` for the Story Spine and mainline drift. For a paragraph, preserve its local claim and citation scope.

Keep stable `CLM-###` claim IDs in `templates/claim-evidence-map.md`. Source locations support claims and citation edges record attribution.

For formal Q2, use `standards/quality-gate-contract.yaml`. Record `q2_claim_evidence_traceability` in `quality-gate-report.md` under `semantic_checks`. Anchor the claim-evidence ledger with structured evidence. Each `evidence_refs` item needs `artifact`, `anchor` and `supports`. Missing required evidence blocks the gate.

Use `references/evidence-verification.md` to check claim coverage from the
actual manuscript, including captions and notes. Record the final location,
exact span and all source bindings. Distinguish project IDs from note-local
IDs. Recheck support separately from depth, flow and paragraph continuity.
Use `references/writing-styles.md` when the user requests a specific style.

## Output Contract

Return the requested outline, text or display with evidence anchors. Keep planned work explicit.

## Quality Bar

Readers can follow the argument from question through evidence to a bounded conclusion. Check numeric and citation consistency where the text changed.
Apply `references/academic-output-rubric.md`.

## Common Pitfalls

Avoid invented results, unsupported mechanisms and a full manuscript pass for a local edit.
