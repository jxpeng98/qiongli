# B2 · Paper reading matrix

`literature/paper_reading_matrix.md` — [note IDs and version]

Do not upgrade an inference into a fact. Preserve the evidence labels from
each note. Record missing support under `unsupported_gap`.

Keep the inspected source version and exact passage binding in `source_anchor`;
use method/dataset/limitations cells to distinguish reports from independent
studies and preserve overlap or ambiguity. Reuse project claim IDs in the Claim
Index; qualify note-local IDs by their note. Carry the same IDs into the summary
and manuscript map. For a cross-source inference, give its own claim ID and name
its contributing claims/anchors. Unknown access or missing text is not contrary
evidence or proof that a paper did not address the question.
For body excerpts, follow the claim-level scope in `workflows/paper-read.md`:
`full_text` must be accompanied by `partial body excerpt`, inspected locations
and missing sections in `source_anchor`/limitations. It is not a whole-paper
access claim or a new retrieval status. Preserve free-form packet provenance
outside the controlled `evidence_limit` field.

## Matrix

| citekey | evidence_limit | theory/framework | method/identification | dataset/source | main finding | limitations | project relevance | source_anchor | inference_strength | gap note |
|---|---|---|---|---|---|---|---|---|---|---|

## Claim Index

| claim_id | claim | supporting_citekeys | source_anchor | evidence_limit | inference_strength | safe_to_use_in_writing |
|---|---|---|---|---|---|---|

## Unsupported Or Under-Specified Items

| unsupported_gap | citekey | missing evidence | next action | blocked claim |
|---|---|---|---|---|
