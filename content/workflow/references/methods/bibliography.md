# Identify works and normalize the bibliography

## Verify identity before formatting

For a single citation, resolve only the disputed fields. Compare the title,
author order, publication date, venue and edition with an inspected publisher,
registration-agency or repository record. A working DOI alone cannot establish
identity. Cite the checked record. Keep missing required metadata and unresolved
`metadata_conflicts` visible, even when export succeeds.

Use available metadata adapters or authorized Host inspection. Preserve the
source URL, record ID, inspected fields, coverage and access failures. Keep
secondary citation counts and availability hints separate from bibliographic
facts. Provider configuration alone establishes no successful lookup.

## Normalize and reconcile records

- Normalize DOI prefixes and resolver URLs to a bare DOI for comparison.
  Preserve genuine identifier characters. Keep repository IDs for works
  without a DOI. Never create synthetic identifiers to complete a record.
- Compare stable identifiers first. A matching title, year and first author
  can suggest a duplicate. Confirm the edition before merging. Distinct
  preprints, versions and conflicting records remain separate.
- Preserve ordered `authors` as supplied `family`/`given` or `literal`, including
  organizations. Do not guess name splits or transliterations.
- Keep the publication type, date, venue, volume, issue, page range, publisher,
  DOI, `source_id` and URL when supported. For BibTeX, use `journal` for an
  article or `booktitle` for proceedings. Preserve title capitalization as needed.
- Preserve every explicit citekey across sorting and re-export. When absent,
  use the exporter's stable key and retain the mapping. Resolve collisions
  against work identity. Flag any proposed key changes and check dependent
  citations before applying them.

## Deliver the requested format

For project exports, `metadata-registry` maintains `bibliography.bib`. Record
merge decisions and their basis in `dedup_log.csv` for formal deduplication.
Keep search provenance and retrieval status intact. Compare rendered records
with source fields and validate syntax. Check ordering, citation mode and
identifier formatting against the actual style. Use
`references/methods/reference-exchange.md` for RIS, CSL-JSON or an authorized
library exchange. Library writes require their own preview and approval.

### Formal outputs

- `Bibliography`: write `RESEARCH/[topic]/bibliography.bib`.
- Optional metadata issue notes may be written to
  `RESEARCH/[topic]/bibliography_metadata_issues.md`.
- Separate finding, interpretation, and implication when citation metadata is
  used in narrative review notes.
- Do not invent citations, authors, titles, venues, years, DOIs, page ranges,
  publishers, datasets, sample sizes, statistical results, or reviewer comments.
- Apply `references/academic-output-rubric.md` before finalizing scholarly prose
  or review artifacts.
