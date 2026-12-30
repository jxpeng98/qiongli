# Exchange verified reference records

Treat Zotero as a local reference database. Do not route scholarly discovery through Zotero by default.
No third-party Zotero plugin is required. Confirm the library and use a preview before a write.

## Export and resolve conflicts

Use `references/methods/bibliography.md` for identity, version, author order,
source IDs and citekeys. Confirm duplicates against the actual edition. A
preprint may report the journal DOI. Preserve distinct versions and any
unresolved conflicts. Citekeys link project artifacts and do not create
native Zotero fields. Record decisions in `dedup_log.csv` when applicable.

Use `qiongli_zotero_search` only for an authorized library lookup with at
least one DOI, title, citekey or year filter. For file delivery choose only
the requested formats. Preserve `RESEARCH/[topic]/bibliography.bib` as the
canonical export and use `RESEARCH/[topic]/references.ris` or
`RESEARCH/[topic]/references.json` for exchange. Pass
`qiongli_zotero_export_import_files.records` as objects, omitting bridge-only
abstract, status, tags and notes. Inspect the result for type, field loss,
order, date, links and citekeys. Note missing fields and conflicts in
`RESEARCH/[topic]/zotero-import-report.md`.

## Write to local Zotero only after explicit confirmation

1. Run `qiongli_zotero_status`.
2. If status is `ok`, run `qiongli_zotero_upsert_references` as a dry-run.
3. Review created, updated, unchanged, skipped, conflict, and failed counts.
4. Write only when the user explicitly approves the reviewed plan. Reuse the
   returned receipt within five minutes with `dry_run: false`,
   `write_intent: "apply"`, and `dry_run_receipt`; do not reuse a receipt or
   apply it to changed arguments.
5. Use DOI-first duplicate detection, then stable identifiers, then title/year.
6. Fill blank Zotero fields by default.
7. Preserve user-curated title, authors, date, publication title, abstract,
   collections, and notes unless the user selects `update_policy:
   "prefer_enriched"`.
8. Add Qiongli review tags such as `qiongli:imported`,
   `qiongli:needs-review` and `qiongli:metadata-conflict`. Use
   `qiongli:crossref-verified` only when the returned verification evidence
   establishes the intended record and checked fields; never tag a provider hit
   as verified merely because Crossref was configured or returned a result.
9. When paper-reading notes are available, pass them as per-record
   `reading_note`, `reading_notes`, `notes`, or structured `note` fields so the
   companion writes them as Zotero child notes. Do not place reading notes in
   `abstractNote` or `extra`.

After apply, inspect each returned result. In the existing import report retain
`record_id`, `citekey`, `source_id`, `item_key`, `select_uri`, library scope and
created/updated/unchanged/skipped/failed status. Use only returned item keys and
select URIs; verify library scope before deriving a group link. Preserve this
mapping on retry and recheck the actual target instead of creating duplicates.
The current Companion targets the personal library. Its DOI and exact arXiv/PMID
URL checks precede unique title/year fallback; distinct source versions/types are
not merged through that fallback. Remove confirmed within-batch duplicates before
preview (`duplicate_items` rejects them); never discard an unresolved version.
Changed inputs, stale receipts, cancellation or partial failure require a new
reviewed dry-run as appropriate. A successful dry-run is not a successful import.

## File fallback

If Zotero Desktop is unreachable, the Qiongli companion is missing, local mode is
disabled, or an upsert fails, generate import files with
`qiongli_zotero_export_import_files`. The report must include counts, conflict
summary, Crossref verification summary, and manual import instructions.
