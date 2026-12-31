# B1 · Search strategy

`search_strategy.md` — [review question, population or corpus, context, constructs]
[Canonical Boolean expression, eligibility, document and venue constraints]
[Duplicate identity rules, unresolved metadata and full-text follow-up]
[Native queries if used, execution log and exceptions]

Replace the example translation and stopping rules with the agreed plan.

## Machine-Readable Search Plan

```yaml
search_mode: systematic_review
concept_blocks:
  - id: c1_population
    label: Population or corpus
    required: true
    terms: []
    phrases: []
    controlled_vocab: []
    exclusions: []
provider_translations:
  - provider: semantic_scholar
    query_id: q1
    translated_query: "replace with provider-specific query"
    filters: {}
    rationale: Initial Semantic Scholar translation; replace with executed query rationale.
filters:
  year_start: ""
  year_end: ""
  language: ""
known_items: []
stopping_rules:
  max_rounds: 2
  stop_when_new_included_below: 3
```
