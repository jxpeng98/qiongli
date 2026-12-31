# Extract and compare evidence

## B2 · Read a paper

For an excerpt, answer from the inspected material and flag missing sections.
Use `templates/paper-note.md` under `RESEARCH/[topic]/notes/`. Reuse the
same note for a verified citekey and version. Keep findings separate from
interpretation and implications. Preserve these fields in notes and rollups.

| Field | Evidence rule |
|---|---|
| `source_anchor` | Citekey and page, section, table, figure, quote, abstract sentence or inspected metadata field |
| `evidence_limit` | `full_text`, `abstract_only`, `metadata_only` or `unavailable`, consistent with the retrieval manifest |
| `inference_strength` | `direct_evidence`, `reasonable_inference` or `unsupported_gap` |
| `unsupported_gap` | What is missing, how it affects the claim and which material would resolve it |

For numerical/design claims, distinguish recruited participants, available
observations and the denominator of the reported analysis. Track allocation,
measurement and analysis units separately; within-class allocation does not
make a between-class treatment individually randomized. Preserve discrepancies
between a design label and the described procedure, or between source passages,
instead of silently reconciling them. Report absent uncertainty or clustering
adjustments as unreported in the material read, not proven absent from the paper.

For formal B2 populate `templates/paper-reading-matrix.md` from the notes
and derive `templates/paper-reading-summary.md` from the same claim IDs,
locators and gaps. A narrow request needs only the selected view. Never infer
unseen samples, methods, results or limitations.

For B1 use screened material in `templates/extraction-table.md`. Keep one
anchored row per finding. Prepare effects only for an applicable synthesis.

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

## Read saved documents

For native saved-document recovery, inspect live capabilities first. When Full
MCP exposes `qiongli_project_document_list` (or CLI `project document list`), read
the registered project's current revision, then request its saved bindings with
`project_id` and `expected_project_revision`. This reads existing consolidation
receipts and their bound captures, not arbitrary files. Follow `nextOffset` with
`offset` and `expected_bindings_sha256=bindingsSha256`, retaining the revision.
The digest binds saved history; current file checks apply to each returned page.
Only `current` entries provide `readArguments` for the body reader. Preserve
`savedSha256`, receipt identity and saved revision separately from current project
revision. `missing`, `changed` or `unavailable` entries have no usable read
arguments: report them and request authorized inspection/review without guessing
or adopting a replacement hash. Files without consolidation receipts are not
discovered. Local receipt integrity does not establish external authenticity,
complete-paper reading or renewed write approval.

When the current reader advertises stage-summary support, this same list includes
saved `context/stage_summaries/STG-*.md` writing units. Use their actual receipt
bindings and read arguments; do not guess a summary path or an absolute project
root. Read the complete selected unit, retaining its claim IDs, review status,
predecessor and source fingerprints. A saved summary may be partial or contain
unresolved claims. Its recovery neither completes a manuscript nor verifies the
claims; compare its source bindings with current packets before continuing.

Choose read scope from the requested question. For continuation or a targeted
check, use the current saved note/summary to identify claims and source locations,
then inspect the supporting passages and needed neighboring context. An observed
pointer or literal search can locate that evidence without first paging through
the entire packet. Read the whole packet when the task requires broad coverage
or its relevant context cannot otherwise be established; do not turn a focused
check into a full-paper reading claim. Notes and summaries are navigation aids,
not substitutes for source support.
Consider both returned text and tool round trips: for a compact packet or claims
spread across many sections, a complete bounded read can cost less than repeated
searches. Use the advertised read limit to choose a useful window, rather than
fragmenting connected evidence into many small requests.

Within the active session, reuse guidance already loaded at the same version and
passages still available in context under the same project revision, path, source
hash and selector/byte range. Avoid rereading them solely because drafting follows
extraction. Read again when context is lost, a binding changes, a contradiction
needs checking or the task requires fresh inspection. A new session first checks
current state and bindings; a saved locator does not establish current access.
Retain source identity/version, headings, captions, units and qualifying text
needed to judge the claim. Fewer calls alone do not establish an adequate review;
record actual coverage and unresolved source or image access in the existing note.

When Full
MCP exposes `qiongli_project_document_read` (or CLI help exposes `project document
read`), use it for an explicitly selected `notes/<citekey>.md`,
`sources/<citekey>/<sha256>.json`, `retrieval_manifest.csv`, or an advertised
`context/stage_summaries/STG-*.md` summary. Supply `project_id`,
`expected_project_revision`, `relative_path` and `expected_sha256` from actual
authorized save/receipt/file evidence; never guess a digest or discover files by
scanning private directories. Read current project state first. The response
binds the whole-file `sha256` even when `content` is truncated. When more of this
view is needed, continue with `nextOffsetBytes` as `offset_bytes`, retaining the
same revision/digest; report partial coverage when stopping early. Each response
is a rechecked file snapshot, not a lock, provenance certification or remote-paper
refresh. A mismatch requires
fresh authorized source inspection and review, not silently replacing the expected
hash. If the capability or known binding is absent, disclose the recovery gap
and use only available authorized Host reads. Older releases and Lite do not
gain this native Full-only capability from these instructions.

For an exact passage in a saved source packet, inspect the actual packet shape.
When CLI help exposes `--json-pointer` or the Full reader schema includes
`json_pointer`, select the observed string field, for example `/segments/2/text`
or `/0/segments/2/text` for an array of retrieval responses. These are examples,
not assumed paths. Escape `/` and `~` inside keys as `~1` and `~0`. The reader
returns decoded text with `jsonPointer` and `selectedTextSizeBytes`; its content,
offsets, truncation and `nextOffsetBytes` now refer to that string. Keep the same
pointer, project revision and whole-file digest on every continuation.

`sha256` and `sourceSizeBytes` still identify the entire raw JSON file. Preserve
its original source URL/version/digest and observed page/section/segment anchor
separately in the reading note. A selected string or byte offset is not a PDF
page, printed page label or proof that the quoted passage supports a claim. Read
the needed neighboring passages/table headings/notes through their actual packet
locations before judging support. Identical text at different pointers remains
distinct evidence locations. Missing, malformed or non-string selectors refuse;
return the unresolved locator rather than guessing or substituting another
passage. Without this capability, use the existing bounded raw read and disclose
that selection/decoding is performed by the Host, not a native passage call.

To locate a remembered phrase in an explicitly bound saved document, check for
`search_text` in the Full reader schema or `project document search` in CLI help.
Use the same project/revision/path/whole-file hash and a short literal query;
omit read-only `offset_bytes` and `max_bytes`. An observed `json_pointer` limits
search to one string; otherwise packets scan decoded string values, including
metadata, while notes and retrieval history scan raw text. Search does not scan
other files. Compare selected sources by searching their known bindings in turn.

Matches are case-sensitive and non-overlapping, with no translation,
normalization or joining across fields. `context_bytes` bounds each side of the
match. Retain `searchScope` and `scannedTextFields` when reporting coverage;
`totalMatches` is a count in this saved scope, not a count of relevant studies.
Use each match's exact `readArguments` to reproduce its context and inspect its
original page/section/version metadata before deciding whether it is body evidence
and supports the claim. A metadata match, mention or matching phrase alone is
insufficient. Expand context with the existing reader when review needs more.

Continue with `match_offset=nextMatchOffset` and
`expected_search_sha256=searchSha256`, preserving query, pointer, context, page
size, source hash and revision. Changed bindings refuse. For no match, name the
saved scope searched; do not infer absence from an unread paper or silently widen
the source scope. Keep unresolved claims explicit. Older installations can use
bounded reads and Host inspection, with that limitation disclosed. Retain reviewed
locators in the existing note/evidence ledger, not a separate search-hit register.
