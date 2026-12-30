---
id: data-dictionary-builder
stage: C_design
description: "Create structured data dictionaries defining every variable's name, type, range, coding, and source."
inputs:
  - type: DesignSpec
    description: "Study design with measures and instruments"
  - type: Instruments
    description: "Survey/measurement instruments"
    required: false
outputs:
  - type: DataDictionary
    artifact: "design/data_dictionary.md"
constraints:
  - "Every variable must have: name, label, type, valid range, coding scheme"
  - "Must flag derived/computed variables with formula"
  - "Must cover all data states (raw, cleaned, analysis-ready)"
failure_modes:
  - "Instrument not yet finalized"
  - "Variable naming conflicts across instruments"
tools: [filesystem]
tags: [design, data-dictionary, codebook, variables, metadata]
domain_aware: false
---

# Data Dictionary Builder Skill

## Purpose

Document the meaning, provenance and allowed values of every dataset field.

## Related Task IDs

- Supports `C3` variable specifications and `C4` data documentation.

## When to Use

Build or update a codebook for collection, cleaning, analysis or release.
For decisions about which variables belong in a model, use `variable-constructor`.

## Inputs

Reuse the design, available instruments, source schemas, variable specifications,
existing dictionary and transformation logs. Distinguish planned fields from
those verified in an actual dataset.

## Process

- Inventory identifiers, administrative fields, instrument items, design fields,
  weights and derived columns by dataset version and state (raw, cleaned and
  analysis-ready). Reconcile names with source headers. Preserve original names
  alongside normalized names, units, formats, labels and value mappings.
- Map items and skip logic to field IDs. Distinguish refusal, unknown, structural
  absence and system missingness. Preserve meaningful zeros and source codes.
- Link each derived field to the approved formula, input IDs and version in the
  variable specification or transformation log. Include the exact rule if the
  codebook must stand alone. Flag conflicts for review.
- Record additions, renames, recodes and removals with version, date and reason.
  Keep restricted identifiers and record values out of shared examples.

| Field ID and state | Label | Type and unit | Range or categories | Missing codes | Source or derivation |
|---|---|---|---|---|---|

## Output Contract

- `DataDictionary`: write `RESEARCH/[topic]/design/data_dictionary.md`.
- Apply `references/academic-output-rubric.md` for evidence, gaps and claim strength.

## Quality Bar

Reconcile the dictionary with the selected dataset version in both directions.
Explain unmatched fields, naming collisions and inconsistent encodings.

## Common Pitfalls

A column label alone cannot explain a reverse-scored item. Do not replace a raw
code with a cleaned interpretation without documenting the mapping.
