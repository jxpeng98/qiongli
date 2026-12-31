# Stage K — Academic Presentation (K1-K4)

Use Stage K when a paper or research project needs a conference talk, seminar deck, defense deck, or compact presentation artifact.

## Stage Inputs

- `RESEARCH/[topic]/context/research_state.md`
- `RESEARCH/[topic]/manuscript/manuscript.md` or a stable outline
- `RESEARCH/[topic]/manuscript/claims_evidence_map.md` or `RESEARCH/[topic]/evidence/claim-evidence-ledger.csv`
- Target audience, time budget, and backend preference: `slidev`, `beamer`, or `pptx`

If inputs are missing, write `RESEARCH/[topic]/context/gap_notes.md` and mark the deck as a planning draft.

For a formal deck, keep claim IDs/source locators in the slide specification or
speaker notes, including units, uncertainty and limitations of shown results.
An illustrative diagram is not observed data. Use readable labels, sufficient
contrast and captions/alternative descriptions for consequential visuals; avoid
color-only distinctions. Check the rendered/exported artifact for clipping,
equations, citations and legibility when tools permit, and disclose unverified
exports. Estimate delivery time and trim to the audience's needs rather than
shrinking everything. A defense also needs questions on the weakest assumption,
alternative explanation and contribution boundary, answered from actual evidence.

## K1 — Plan the talk

In `presentation/presentation_plan.md` record audience, venue, one-sentence
thesis, time by section, essential evidence, cuts and likely objections.
Build an argument for the occasion instead of mirroring each paper section.

## K2 — Specify slides

Use `presentation/slide_deck_spec.md` for assertion headings, evidence,
visual treatment and layout. Map each evidence slide to its source or a gap.
Include speaker notes for demanding material.

## K3 and K4 — Build the selected format

Reuse the K2 specification. Follow `references/methods/slidev.md` for K3
or `references/methods/beamer.md` for K4. Keep the shared bibliography
in `presentation/slides.bib`. Preserve both decks' keys when updating it.
Report actual render results and missing prerequisites per requested format.

## Stage Handoff

Carry completed files, audience, format, timing, evidence gaps, Q&A risks and
the next revision into `RESEARCH/[topic]/context/stage_handoff.md`.
