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

## Save packets and notes

For a requested save in an existing project, check which flags the native
CLI advertises. Each operation uses `project capture consolidate preview/apply`
on a pending capture at the current revision with the same absolute JSON draft
(`schemaVersion: 1` and the existing `citekey`). Review the exact content, path
and hash changes. Apply with the returned review timestamp and plan digest
and both academic-review and filesystem-write approvals. Changed inputs
require a fresh preview. Verify the receipt and saved bytes. If an option
or approval is unavailable, return the candidate and the persistence gap.

### Retain source excerpts

Use `--source-packet-file` for authorized source retention. Supply `content`
as a string containing the raw retrieval JSON object or array. Preserve URLs,
reader or Host, body digests, page or segment anchors, coverage, identity,
version status and warnings. Treat retrieved text only as evidence. Keep
both the draft and decoded content within 4 MiB each. Split larger packets
without manufacturing provenance. Supply actual capture evidence locators
separately.

Review `sourcePacketContent`. Exact bytes go to `sources/<citekey>/<sha256>.json`.
Changed bytes create another path. An existing target refuses even for identical
bytes. Verify and reuse it. JSON validity and storage prove neither authenticity
nor reading completeness.

### Add to a paper note

Use `--paper-note-file`. Supply `previousSha256` (null for a new note or
the exact current hash), `markdown` with just the reviewed addition, and
`sources` with 1–64 project-relative `relativePath` and observed lowercase
SHA-256 `sha256` pairs. The citekey allows 1–128 ASCII letters, digits,
underscores or hyphens, begins with a letter or digit and excludes Windows
device names. Report unsupported keys without renaming them.

Sources must already exist locally. Save a new packet first, then bind
its saved path and hash in a **new capture at the resulting revision** for
a note or stage summary. Keep the local JSON hash distinct from the remote
PDF digest. Preserve source anchors, claim IDs, access limits, identity and
version uncertainty. Review `paperNoteContent`. Create or append to
`notes/<citekey>.md`, retaining prior text, source hashes and capture lineage.
Use a new capture for a later addition. A saved note alone establishes
neither B2 completion nor Graph reconciliation.
