# Extract and compare evidence

## B2 · Read a paper

For an excerpt, answer from the inspected material and flag missing sections.
For each formal note under `RESEARCH/[topic]/notes/`, use `templates/paper-note.md`
and preserve the citation, version, question, constructs, method, data, unit,
finding and limits. Keep each finding separate from interpretation and project
implications. Include the following evidence fields in notes and rollups.

| Field | Evidence rule |
|---|---|
| `source_anchor` | Citekey and page, section, table, figure, quote, abstract sentence or inspected metadata field |
| `evidence_limit` | `full_text`, `abstract_only`, `metadata_only` or `unavailable`, consistent with the retrieval manifest |
| `inference_strength` | `direct_evidence`, `reasonable_inference` or `unsupported_gap` |
| `unsupported_gap` | What is missing, how it affects the claim and which material would resolve it |

Do not infer unobserved results, samples, methods or limitations. Use
`templates/paper-reading-summary.md` or `templates/paper-reading-matrix.md`
for B2. For formal B1 extraction use the screening decisions and
`templates/extraction-table.md`. Keep one anchored row per finding with the
effect or qualitative theme if available. Only prepare effect inputs for an
applicable quantitative synthesis.

## B6 · Map relationships across studies

Optional subject check · `skills/B_literature/literature-mapper.md` (political economy or geoeconomics). Apply only the relevant checks from an installed overlay.

Choose a clustering basis that answers the question, such as mechanism,
method, population, level, context or competing theory. A chronological list
cannot establish a cluster. Preserve the exact `Included Studies` table in
`templates/literature-map.md` and stable `LC-###` IDs. Assign a primary cluster
and optional secondary link or explain an outlier. Retain source anchors
and evidence limits for each placement.

For each cluster compare the core claim, representative papers, evidence,
convergence, counterexamples and unresolved problems. Explain relationships
such as competition or differing boundary conditions with source locations.
In `RESEARCH/[topic]/literature/literature_map.md` connect the project to a
specific unresolved issue. Use `unsupported_gap` when novelty is unverified.
