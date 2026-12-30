---
id: reference-manager-bridge
stage: B_literature
description: "Compatibility name for citation-formatter. Reference Manager Bridge."
inputs:
  - type: Bibliography
  - type: PaperNotes
  - type: SearchResults
    required: false
outputs:
  - type: Bibliography
    artifact: "bibliography.bib"
  - type: RISExport
    artifact: "references.ris"
  - type: CSLJSONExport
    artifact: "references.json"
  - type: ZoteroImportReport
    artifact: "zotero-import-report.md"
tools: [filesystem, metadata-registry, zotero]
tags: [literature, references, Zotero, Mendeley, EndNote, BibTeX, RIS, CSL-JSON]
domain_aware: false
---

# Reference Manager Bridge

## Purpose

Use `skills/B_literature/citation-formatter.md` for this request.

## Process

Select only the relevant part of `references/methods/reference-exchange.md`. B5 · Export RIS or CSL-JSON, or preview and verify a Zotero change.
Preserve the requested scope and formal task outputs.
