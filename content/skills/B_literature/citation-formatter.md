---
id: citation-formatter
stage: B_literature
description: "Identify the correct work, repair a bibliography or exchange selected records with a reference manager."
inputs:
  - type: PaperNotes
  - type: Bibliography
    required: false
outputs:
  - type: Bibliography
    artifact: "bibliography.bib"
tools: [filesystem, metadata-registry]
tags: [literature, citations, BibTeX, APA, metadata-integrity]
domain_aware: false
---

# Manage references and citations

## Purpose

Identify the correct work, repair a bibliography or exchange selected records with a reference manager.

## When to Use

- Resolve conflicting source identities or normalize DOI, citekeys and bibliography.bib for B5 → `references/methods/bibliography.md`.
- B5 · Export RIS or CSL-JSON, or preview and verify a Zotero change → `references/methods/reference-exchange.md`.

## Inputs

Use cited passages, source records, stable keys and the requested output format. Private library access requires authorization.

## Process

Resolve identity and edition before formatting. Prefer verified metadata, retain competing versions and preserve user-curated fields.

## Output Contract

Deliver the requested records and flag unresolved identities. For a library change, preview the exact diff first.
For formal outputs follow the selected row in `references/task-routes.md`.

## Quality Bar

Citekeys resolve to the intended edition. Report missing required metadata and duplicate conflicts separately from style fixes.
Apply `references/academic-output-rubric.md`.

## Common Pitfalls

A DOI match alone cannot establish support for a claim. An export does not authorize library changes.
