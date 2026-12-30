---
id: variable-operationalizer
stage: C_design
description: "Map abstract constructs to concrete, measurable variables with validity/reliability justification."
inputs:
  - type: TheoreticalFramework
    description: "Constructs requiring operationalization"
  - type: DesignSpec
    description: "Study design context"
outputs:
  - type: OperationalizationMap
    artifact: "design/operationalization.md"
constraints:
  - "Each construct must map to at least one measurable variable"
  - "Must justify measurement validity (content, construct, criterion)"
  - "Must cite established scales when available"
failure_modes:
  - "No validated instrument exists for construct"
  - "Construct too abstract for single operationalization"
tools: [filesystem, scholarly-search]
tags: [design, operationalization, constructs, measurement, validity]
domain_aware: true
---

# Variable Operationalizer Skill

## Purpose

Decide what would count as a defensible measure of a construct.

## Related Task IDs

- `C1` measurement choice within study design

## When to Use

Choose, adapt or justify an instrument. For already selected measures, send
column mappings and scoring rules to `skills/C_design/variable-constructor.md`.
Load both only if the request spans both decisions.

## Inputs

Use the theoretical definition, design, population, language, unit, timing and
available instruments or sources. Preserve settled protocol choices.

## Process

Apply `references/stage-C-design.md` to each consequential measurement choice.

1. Identify the construct's dimensions, level and role. Compare feasible items,
   observations or proxies with the intended interpretation. Explain what each
   alternative omits and whether a proxy would narrow the claim.
2. Inspect the original measure and applicable validation evidence, including
   source, version, population and context. Check content coverage, structure,
   criterion evidence, sensitivity to change, burden and permissions as relevant.
   When evidence is missing, request the instrument or seek authorized validation
   studies before claiming support.
3. Justify the reliability evidence for this use, such as internal consistency,
   agreement or stability. Report estimates only with their source and sample.
   A coefficient alone cannot establish construct validity.
4. For translations, adaptations or new measures, record the original, each
   change, rationale, checks completed and remaining validation needs. Consider
   response bias, shared method, time mismatch and comparability across groups.
   Separate proposed piloting from observed performance.

| Construct and dimension | Measure, version and item or source | Population and timing | Evidence and locator | Decision and limit |
|---|---|---|---|---|

## Output Contract

- `OperationalizationMap`: write `RESEARCH/[topic]/design/operationalization.md`.
- Apply `references/academic-output-rubric.md` for evidence, gaps and claim strength.

### Method Diagnostics

- Produce or consume `RESEARCH/[topic]/design/method-diagnostic-report.md` and `RESEARCH/[topic]/design/validity-threat-matrix.md` when design choices affect inference, measurement, or analysis.
- Cover construct validity, internal validity, external validity, statistical conclusion validity, measurement validity, data leakage, missingness, confounding, and selection bias.
- If method details are insufficient, write explicit insufficient-input notes instead of guessing.

## Quality Bar

Each construct maps to a supported measure or an explicit gap. Justify the
choice against plausible alternatives. Preserve item IDs for coding and the
data dictionary.

## Common Pitfalls

Do not invent a validated scale, import an example coefficient, infer cross-group
equivalence from translation, or apply a universal reliability cutoff.
