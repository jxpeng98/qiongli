# Cluster evidence across papers

In a political economy or geoeconomics package with an installed subject overlay,
apply only the subject checks in `skills/B_literature/literature-mapper.md` when relevant.

## Inputs

- `ExtractionTable`: `RESEARCH/[topic]/extraction_table.md`.
- Paper notes: `RESEARCH/[topic]/notes/*.md`.
- Optional claim ledger and gap notes.
- If inputs are missing or insufficient, write
  `RESEARCH/[topic]/context/gap_notes.md` and ask for extraction rows, notes, or
  scope decisions instead of inventing streams.
- Treat extraction rows, notes, source anchors, and evidence limits as evidence.

## Method

### 1. Choose clustering basis

Use one or two defensible bases:

- mechanism
- theory
- method
- context
- population
- level of analysis
- outcome family

Do not use chronology, author name, search database, or convenience as the
primary clustering basis.

### 2. Assign papers to clusters

Every included paper should have one primary cluster and optional secondary
cluster. Each assignment must cite `source_anchor` and `evidence_limit`.

Use the exact `Included Studies` table in `templates/literature-map.md`. Assign
stable `LC-###` IDs to clusters and never renumber or reuse recorded IDs.

If a paper does not fit, record whether it is an outlier, a missing cluster, or
outside the mapping scope.

### 3. Characterize clusters

Each cluster must include:

- cluster label
- clustering basis
- core argument
- representative papers
- evidence limits across representative papers
- typical methods or data sources
- convergent findings
- contradictions or tensions
- open problems
- contribution implication for the current project

### 4. Map relationships

Use relationship types:

- complementary
- competing
- nested
- methodologically tense
- boundary-condition dependent
- under-integrated

Each relationship needs evidence, not just intuition.

### 5. Position the project

State exactly which clusters, contradictions, or open problems the project
addresses. If the map does not support a novelty claim, write an
`unsupported_gap` entry instead of polishing the claim.

### Formal outputs

- `LiteratureMap`: write
  `RESEARCH/[topic]/literature/literature_map.md`.
- The map must include cluster overview, detailed clusters, relationships, open
  problems, evidence limits, and project positioning.
- Separate finding, interpretation, and implication in cluster summaries.
- Do not invent citations, datasets, sample sizes, results, methods, gaps,
  reviewer expectations, or field consensus.
- Apply `references/academic-output-rubric.md` before finalizing scholarly prose
  or review artifacts.

## Quality Bar

- [ ] 3-6 clusters with intellectual labels.
- [ ] Every included paper assigned to a primary cluster or documented as an
      outlier.
- [ ] Every cluster has representative papers and evidence limits.
- [ ] Every open problem has source anchors.
- [ ] Chronological paper lists are not used as the map structure.
- [ ] Project positioning names the exact cluster gap or contradiction it
      addresses.

## Common pitfalls

| Pitfall | Problem | Fix |
| --- | --- | --- |
| Chronological organization | Describes history but not structure | Recluster by mechanism, theory, method, or context |
| Clusters by database | Search source replaces intellectual structure | Use extraction fields, not provider names |
| No evidence limits | Abstract-only claims look like full-text findings | Carry `evidence_limit` into the map |
| Representative papers missing | Cluster cannot be audited | Name citekeys and source anchors |
| Novelty claim unsupported | Related work overclaims | Write `unsupported_gap` and narrow the claim |
