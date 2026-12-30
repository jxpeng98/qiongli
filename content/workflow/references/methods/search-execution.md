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

1. Use `templates/search-strategy.md` for `RESEARCH/[topic]/search_strategy.md`.
   Record the question, scope,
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

## Screening readiness

Apply these mode-aware gates after provider execution and deduplication. Use
`templates/search-diagnostics.md` for `RESEARCH/[topic]/search_diagnostics.md`.
Preserve its fields and sections, including actual provider and query coverage,
known-item recall, deduplication ratio, gaps, flags and next actions.

| Evidence | `systematic_review` or `review_grade` | `targeted_search` |
|---|---|---|
| All providers failed | Block | Block |
| Only one productive provider | Require at least two productive providers | Warn and limit scope |
| Required concept block has zero-hit queries | Revise or justify the block | Record a warning |
| Known item missing | Recover, justify exclusion or document a search gap before reassessing readiness | Document before any later upgrade |
| `weak_screening_readiness` | Unresolved weak screening readiness blocks review-grade screening | Allow limited triage only |

Use systematic mode for PRISMA or comprehensive claims. A focused scan,
seed search or venue check cannot be presented as exhaustive. Carry flags into
screening and use unresolved concepts to select citation-tracing seeds.
Preserve protocol limits unless an authorized amendment changes them.
