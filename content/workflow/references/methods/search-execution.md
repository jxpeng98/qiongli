# Execute and document a literature search

## Choose scope and execution mode

For a few papers, use the requested topic and filters, verify relevant
records and return persistent links, relevance, evidence limits and any
shortfall. A bounded search can stay in chat. Screening, citation tracing,
full-text access, export and library changes each need their own scope.

The workflow/router owns `qiongli_search_plan` creation and `search_execution_mode` selection.
Hybrid search coordination belongs to the workflow/router layer.
Treat `scholarly-search` as the primary discovery layer. The canonical execution path in this repo is the MCP/provider stack.
Record which configured scholarly provider overlay was actually used.
Provider layer owns provider calls, active agent owns platform-native search,
and this skill owns logging, normalization, dedupe, and diagnostics.
MCP servers must not call Codex or Claude native search directly.

- `hybrid_search` keeps provider and Host results distinct. In `native_only`
  the Host can search without a provider. For `provider_connected`, record
  actual provider calls. In `strategy_only`, report the plan and no execution.
- Record `provider_capability_mode` separately. Preserve `mcp:<provider>`,
  `native:codex_web_search`, `native:claude_web_search` and `user_corpus`
  provenance. Use `references/literature-provider-routing.md` for availability,
  recovery and permission boundaries. Google Scholar is supplemental, not the default.
- For unstable vocabulary or citation expansion, read the applicable section
  of `references/methods/search-expansion.md`. Exact title/DOI and year or
  venue filters apply to inspected candidates only. Record unknowns and
  reasons for scope changes. Never silently broaden eligibility.

## Execute through the MCP/provider layer

For formal B1, validate the plan and record the following under the approved
project. Follow the schemas in `references/stage-B-literature.md`.

1. In `RESEARCH/[topic]/search_strategy.md`, record the question, scope,
   eligibility, concept blocks, seed expectations, query IDs, translations,
   filters, deduplication policy and any `native_search_queries`.
2. Run authorized calls. Preserve provider, interface, exact query, timestamp,
   counts, rate limits and failures in `search_log.md`. A planned query or
   provider outage cannot establish zero results.
3. Normalize candidates in `search_results.csv`. Append identity decisions
   with original record ID, retained ID and rationale to `dedup_log.csv`.
   Respect version differences. Use `references/methods/bibliography.md` for
   verified records and `references/methods/reference-exchange.md` only for
   requested exports or library actions.

## Decide whether screening can start

Use `templates/search-diagnostics.md` for `search_diagnostics.md`. Record
targeted or systematic mode, coverage by query and source, known-item recall,
usable results by concept, deduplication ratio, unresolved clusters, limits
and next actions. Apply `references/literature-search-quality-contract.md`.

Review-grade work needs diagnostics, at least two productive providers,
recall of required seeds, no unresolved zero-hit required block and no
unresolved weak screening readiness. Explain which prerequisite failed and
what could resolve it. Targeted work can proceed with explicit limitations
without claiming exhaustive coverage.
