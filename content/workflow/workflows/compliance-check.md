---
description: "Check reporting requirements, research integrity, and writing style before submission."
---

# Compliance Check Workflow (G-Stage)

See `references/stage-G-compliance.md`.

Run a thorough compliance and polish pass on a complete or near-complete manuscript. This ensures the study adheres to field-specific reporting guidelines, maintains logical consistency, and adopts the correct academic tone.

Canonical Task IDs:
- `G1` Reporting completeness
- `G2` PRISMA compliance
- `G3` Cross-section integrity
- `G4` Tone & Style Normalization

## Project Context

$ARGUMENTS

## Workflow Steps

## Academic Boundary Review

Before drafting this stage's checkpoint outputs, use `references/methods/research-boundaries.md` when `context/boundary_review.md` is missing, stale, or contradicted by the current task. Continue within the locked boundary when the artifact already answers the stage question. Narrowing is allowed; broadening requires a new boundary review entry with a revisit trigger.

For compliance work, lock reporting checklist fit, claim-evidence mismatches, and disclosure boundaries before sign-off.

Reuse project context. Confirm the destination before saving if unclear.

### Step 1: Select Checking Scope
Ask the user what kind of compliance checks they want to run (they can pick multiple):

1. **G1 Reporting Completeness Check**
   - Matches study type (e.g., RCT → CONSORT, Observational → STROBE, Qualitative → SRQR).
   - *Requires*: `manuscript/manuscript.md`
   - *Uses skill*: `reporting-checker`

2. **G2 PRISMA Compliance (Systematic Reviews Only)**
   - Item-by-item PRISMA 2020 verification.
   - *Requires*: `search_log.md`, `extraction_table.md`, `manuscript/manuscript.md`
   - *Guidance*: `references/stage-G-compliance.md`

3. **G3 Cross-Section Integrity Check**
   - Verifies that RQs match Methods, and Methods match Results (claim-evidence mapping).
   - *Requires*: `manuscript/manuscript.md`
   - *Uses skill*: `manuscript-architect`

4. **G4 Tone & Style Normalization**
   - Strips subjective fluff, fixes over-claiming, and applies an objective academic voice.
   - *Requires*: `manuscript/manuscript.md`
   - *Guidance*: `references/stage-G-compliance.md`

### Step 2: Execution & Output
For each selected check, run the associated skill and output into the canonical paths:
- G1 → `RESEARCH/[topic]/reporting_checklist.md`
- G2 → `RESEARCH/[topic]/prisma_checklist.md`
- G3 → `RESEARCH/[topic]/manuscript/claims_evidence_map.md`
- G4 → `RESEARCH/[topic]/compliance/tone_normalization.md`

Begin execution by asking for the project topic and desired checks.
