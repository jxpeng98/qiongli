# Check claims against sources

Read **Verify a claim** for a comparison, **Record support** for a formal ledger
or **Citation risk** before final delivery. A passage check can stay in chat.

For formal work, identify source-dependent and inferential claims from the
actual manuscript, including captions, notes and background. Use
`references/evidence-verification.md` for manuscript-first coverage and
re-review after changes. Map each assertion to a row or explicit gap with
its final location and exact candidate/source bindings. A direct chat edit
does not require creating a ledger.

## Verify a claim

1. Fix the requested passage, candidate version, claim IDs, citekeys and source
   revisions or digests. Include uncatalogued claims. Give reviewers original
   passages, tables, notes and access limits. An author's summary, digest or
   previous verdict cannot establish support.
2. Match the exact edition and material inspected. Check population, setting,
   comparison, design, outcome, time, direction, magnitude and uncertainty.
   Read relevant methods, limitations and contrary findings. Separate reported
   results, the authors' interpretation and inferences added by the draft.
3. Check units, denominators, assignment versus analysis units, repeated
   observations, overlapping reports, footnotes and model labels. Distinguish
   reported values from computations made with available inputs. For qualitative
   work, separate quotations in context, themes and interpretation. Published
   excerpts alone cannot establish prevalence or saturation.
4. For each claim return both locators, inspected scope, judgment, reason and
   the smallest warranted correction. Preserve supported clauses. Identify
   missing images, supplements or passages and the exact check they prevent.
   A link, download, caption or abstract cannot establish unseen details.

Use the coverage table in `templates/agent-review-packet.md` for a formal review.
Distinguish **supported within stated limits**, **contradicted**, **insufficient
evidence** and **not checked**. Report the unchecked remainder even with no
findings. These judgments confer neither a ledger status nor write approval.

For required independent execution use `skills/Z_cross_cutting/model-collaborator.md`.
Role-play stays self-review. A reviewer without a dispatch receipt leaves
independence and execution identity for the coordinator to verify. A model
review is never human sign-off. Route design uncertainty to C/E/I for a
specific diagnostic, missing sources to a bounded search with actual queries,
results and access limits. A source check cannot certify search completeness.

The coordinator reconciles findings against passages and submits any candidate
through preview/approval/CAS. When a source or candidate changes, preserve
the previous review and recheck affected decisions and downstream claims.
Record revision, reason and resumption condition in the existing log, handoff
and collaboration trace. New access to a passage need not imply a paper correction.

## Record support

For central claims use `RESEARCH/[topic]/evidence/evidence-ledger.md` and
`RESEARCH/[topic]/evidence/claim-evidence-ledger.csv`. Keep the header from
`templates/claim-evidence-ledger.csv`.

- `claim_type` takes `finding`, `interpretation`, `implication`, `method_assumption`,
  `limitation` or `speculation`.
- `evidence_type` takes `paper`, `dataset`, `analysis_result`, `theory`, `artifact`
  or `gap_note`. For unsupported claims use `evidence_type=gap_note` linked to
  `RESEARCH/[topic]/context/gap_notes.md`.
- Maintain at least one row per central claim, one per distinct source/location.
  Keep the same ID, atomic text and type in all rows and in
  `manuscript/claims_evidence_map.md`. Reuse IDs across submission, rebuttal and
  slides. Propose IDs for new claims and repair conflicts explicitly.
- `supported` requires inspected support, `source_id`, `source_location` and
  `artifact_path`. Uncertain support stays `needs_evidence`. Report confidence
  as `high`, `medium` or `low` with limitations. A duplicate row adds no evidence.
- For papers use the exact citekey as `source_id`. The Graph joins neither titles
  nor DOI aliases. Its support anchor binds claim, source, location and artifact,
  independent of row order. Open the record at the bound revision for limitations.

For detailed attribution and release checks follow `references/citation-risk-policy.md`.

## Citation risk

For final manuscript, proofreading, citation, submission, rebuttal and presentation
work, report risks in `RESEARCH/[topic]/proofread/citation-risk-report.md`
using `templates/citation-risk-report.md`, or include its sections in the relevant
review when allowed. Formal J3 retains both outputs.

| Flag | Check |
|---|---|
| `missing_source` | A claim lacks a source pointer |
| `source_not_in_bibliography` | The ledger paper key is absent from `bibliography.bib` |
| `weak_support` | A related source does not establish the assertion |
| `wrong_construct` | Construct, population or mechanism differs |
| `outdated_source` | Time-sensitive evidence is stale |
| `review_as_primary` | A review substitutes for the primary empirical result |
| `citation_pile` | Citations accumulate without synthesis |
| `invented_metadata` | Project evidence cannot verify a bibliographic field |

Use primary studies for their findings, reviews for field context, theory for
constructs and mechanisms, method sources for estimators and standards, and
datasets or code for provenance. Keep unresolved items as gaps.

## Recoverable passage locations

For a claim supported by a saved source packet, keep the packet's existing
project-relative path as `artifact_path` and its observed original passage
location in `source_location`. Include the actual JSON pointer and any decoded
UTF-8 byte range used to select that passage, alongside the original page,
section or table locator when available. The packet's content-addressed path
binds its whole-file SHA-256; retain remote document digest/version separately
in the existing note/retrieval record. Do not substitute a note hash or PDF hash
for the packet hash, or infer a printed page from extraction order.

Reuse the source-bound saved-document readback procedure in
`workflows/paper-read.md`. The Graph opens the ledger record; it does not parse
this location text into an automatic PDF jump or certify the support relation.
The Host follows observed bindings and compares the actual passage with the
claim through `references/evidence-verification.md`. Missing/changed sources or
ambiguous locations stay unresolved; a recovered quotation alone does not mark
a claim `supported`. Preserve prior locations and reviews when sources change.
