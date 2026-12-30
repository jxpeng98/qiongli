---
id: academic-searcher
stage: B_literature
description: "Find relevant studies or establish a defensible review corpus. Keep a request for a few papers small."
inputs:
  - type: RQSet
  - type: ConceptMap
    required: false
  - type: SearchQueryPlan
    required: false
outputs:
  - type: SearchQueryPlan
    artifact: "search_strategy.md"
  - type: SearchResults
    artifact: "search_results.csv"
  - type: SearchLog
    artifact: "search_log.md"
  - type: DedupLog
    artifact: "dedup_log.csv"
  - type: SearchDiagnostics
    artifact: "search_diagnostics.md"
tools: [filesystem, scholarly-search, metadata-registry]
tags: [literature, search, databases, MCP, reproducibility, diagnostics]
domain_aware: false
---

# Find and screen literature

## Purpose

Find relevant studies or establish a defensible review corpus. Keep a request for a few papers small.

## When to Use

- B1_5 · Expand concepts and check seed recall → `references/methods/search-expansion.md`.
- B1 or a quick search · Choose sources, run authorized queries and assess coverage → `references/methods/search-execution.md`.
- B3 · Trace a seed and append deduplicated records → `references/methods/search-expansion.md`.
- B1 screening · Check search_diagnostics.md before eligibility decisions → `references/methods/screening.md`.

## Inputs

Use the question, seed works, scope and available provider status. A formal review needs its protocol.

## Process

Separate discovery coverage from full-text access. Keep query and record provenance. A plan, candidate or abstract cannot establish a verified finding.

For formal B1, preserve `search_diagnostics.md` and apply `references/literature-search-quality-contract.md`. Use `references/literature-provider-routing.md` when execution or access is at issue.

## Output Contract

Return a short, sourced selection or an auditable search and eligibility trail, as requested.
For formal outputs follow the selected row in `references/task-routes.md`.

## Quality Bar

Report the search mode, actual coverage, exclusions and remaining gaps. Preserve the agreed screening and independent review gates.
Apply `references/academic-output-rubric.md`.

## Common Pitfalls

Zero hits can reflect access or vocabulary gaps. Do not silently loosen eligibility.
