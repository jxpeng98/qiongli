# Stage F — Manuscript Writing (F1–F6)

This stage turns artifacts into a publishable narrative: outline → draft → claims/evidence → figures/tables → abstract/title.

For formal F1–F6 use the selected output row in `references/workflow-contract.md`.
A proposal or opening report has its own section below and no separate task ID.

## Quality gate focus

- `Q1` (question-to-method alignment): intro/method/results must answer the same RQ(s).
- `Q2` (claim-evidence traceability): check during drafting/revision; `F4` and `G3` record formal coverage.
- Semantic gate report: update `quality-gate-report.md` with `q2_claim_evidence_traceability`; evidence must anchor central claims to the claim-evidence ledger, source notes, analysis outputs, citations, or explicit gap notes.

## Writing Harness Contract

This shared contract applies to Stage F workflows, skill cards and role prompts.
It specifies the result and boundaries; the active model chooses how to reach it.
Formal task outputs and Q1/Q2 gates above remain required for the selected task.
A direct paragraph answer does not require the full artifact set or a gate report.

### Trace the text being written

Use `references/evidence-verification.md` for manuscript-first claim detection
and source traversal during drafting and revision. Start from the actual text,
not only a completed reading note or a pre-existing claim map. Cover substantive
assertions throughout the requested unit, including background, methods, results,
discussion, captions and explanatory notes. Track independently supported clauses;
new explanations and connective inferences can introduce claims too.

Draft from inspected evidence with its scope and locator available. If a useful
explanation needs an uninspected premise, inspect the authorized source or keep
that premise as a named gap; do not draft it as fact and attach a nearby citation
afterward. Reconcile changed wording, attribution and manuscript location with
the final claim/source records. This is part of writing the selected unit, not a
requirement to start F4 or a separate reviewer for every chat paragraph.

### Result-to-claim decisions

Apply the three questions in `references/academic-output-rubric.md` to the claims
that determine the requested text. Inspect the current output/source and inherited
limits before reusing a draft or interpretation.

| What must be decided? | Evidence needed | What can proceed? |
|---|---|---|
| Is this a result we can report? | Executed output or inspected source excerpt, version, sample/denominator, units and uncertainty or qualitative context | Draft verified findings. An unexecuted analysis remains planned; inconsistent numbers block that numerical claim until reconciled, while unaffected text can proceed |
| Which wording does the evidence support? | C's claim type and assumptions, E/I's findings, source anchors and failed checks | State the strongest supported claim. Remove or narrow an unsupported causal/mechanistic assertion; adding "may" alone does not supply evidence |
| Can we interpret magnitude or practical importance? | Metric, scaling, time horizon, population and a justified benchmark or conversion inputs | Explain the available estimate and uncertainty. Missing context limits the practical translation; do not manufacture a benchmark or substitute an example number |
| How do contrary findings affect the argument? | Comparable results, negative cases, prespecified/exploratory status and source-specific limitations | Integrate supported convergence/divergence. An unexplained contradiction stays visible; choose narrower prose rather than inventing a mechanism |
| Is the requested text complete? | Its source-to-claim checks, applicable formal outputs and unresolved dependencies | Return the checked unit, or label the specific incomplete part. Separate an evidence-bounded draft from a gate pass or submission-readiness claim |

Carry the claim ID, source locator, supported wording and limiting assumption in
the existing interpretation artifact and claim-evidence records when those are in
scope. On a changed upstream result, identify dependent manuscript passages,
tables, abstracts and recommendations; revise them together within authorized
scope or name the remaining affected work in the handoff. Do not silently reuse
the old estimate or promote a previous review into evidence for the new claim.
Use **Re-review after a source change** in `references/evidence-verification.md`
to inspect indirect inferences and unmapped uses as well as recorded links.

### Direction and freedom

- Reuse relevant source material and settled decisions, including
  `context/boundary_review.md`, `context/decision_log.md`,
  `context/stage_handoff.md` and `review/self_critique_log.md` when present.
- Keep a coherent **Story Spine**: what the text argues, the section's job,
  evidence supporting its central claim and where that claim stops. Reuse an
  existing outline; a short edit needs no separate Story Spine presentation.
- Choose structure, drafting order, tools and chunk size from the requested
  length, evidence dependencies and risk. A bounded section may be drafted and
  checked as a whole. Split longer work when checkpoints help catch a specific
  risk, a dependency remains unsettled or the user requests staged delivery.
- Follow the user, venue or agreed protocol when it specifies a structure or
  review process. Do not infer extra approval steps from a template or role name.

### Evidence and quality

Shared evidence, meaning-preservation and authorization rules apply to every
writing card. Chapter structures, title formulas, clustering counts and analytical
lenses are optional aids unless the user, paper type or verified venue requirement
makes them necessary. Local venue profiles are discovery aids; distinguish sourced
requirements from editorial advice before using either as a completion gate.

- Check for mainline drift, unsupported claims, logic jumps, contradiction with
  settled decisions, and generic or vague claims. Preserve source meaning,
  numbers, citations, uncertainty and the distinction between findings,
  interpretation and implication. Never infer measurement from a study label.
- Match analytical depth to the section's job and evidence. Discussion should
  explain what the findings mean; methods and results may be descriptive.
  Mechanisms, tensions, alternatives and implications are useful lenses, not a
  per-paragraph quota. Narrow claims when evidence cannot support more depth.
- Interpret qualitative themes when supported, keeping quotations and episodes
  as evidence anchors. Do not invent mechanisms, negative cases or theoretical
  contributions to satisfy a writing template.
- Preserve the design's claim type from Stage A/C and the selected discipline
  guide. A predictor is not necessarily a cause, an indirect path is not a
  demonstrated mechanism, and a source interpretation is not a measured effect.
- Check numerical statements against the actual result: population, denominator,
  units, direction, time window and uncertainty. Distinguish statistical from
  substantive importance. A nonsignificant result does not establish equivalence;
  equivalence/noninferiority claims need their own design, margin and analysis.
- Preserve the source's level of methodological detail. A named analysis or
  transformation does not establish its unreported grouping, parameters or
  implementation. Check those qualifiers against the source before compressing
  prose; omit unsupported detail or label a necessary inference explicitly,
  rather than presenting a customary procedure as a reported fact.
- Separate planned from performed methods and confirmatory from exploratory
  analyses. Account for deviations, missing observations and null/contradictory
  findings before compressing results into an abstract or recommendation.
- For theory/humanities, make premises, source interpretation, objections and
  scope inspectable without forcing empirical section names. For mixed methods,
  explain what integration adds and where the strands disagree.

### Readable, specific prose

Apply readability while composing every requested section, including methods,
results and discussion, not only the literature review or a later J2 polish.
Use `references/scholarly-voice.md` for the shared clarity decisions and English
or Chinese phrasing. Keep a recognizable subject, clear referents and an information
order that lets each sentence develop the preceding point. Explain the actual
relation between ideas before adding a transition. Abstract nouns, stacked
modifiers and translated clause order must not obscure who does what or what a
finding means. Retain necessary technical terms and qualifications; neither
ornate phrasing nor uniformly short sentences establishes scholarly quality.

Make detail serve the argument: unpack a consequential concept, comparison or
inferential step with inspected evidence. Removing repeated generalities is
compatible with explaining the important point more fully. During revision,
preserve quotations, numbers, citation attribution and the author's intended
meaning; flag unresolved ambiguity rather than silently choosing a new claim.
When shortening, preserve the evidence-to-conclusion step. A compact sequence of
claims without their reasons remains shallow; replacing those reasons with an
abstract label does not repair it. Explain the relevant relation directly, with
the amount of detail the reader needs to assess it.

When a paragraph is shallow, locate the missing step: what the evidence actually
shows, how it bears on the paragraph's point, or what follows for this paper.
Explain that step with available source detail. Define a consequential term at
first use, unpack a comparison's basis, and explain how an inference follows
from its premises. A list of authors or a paraphrase of results cannot substitute
for the needed explanation. Unsupported mechanisms, extra citations and longer
sentences do not add depth.

Across paragraphs, carry forward a specific established point or unresolved
question. Check whether the next paragraph answers, qualifies, contrasts with or
builds on it; supply the missing reasoning or reorder within the authorized edit.
Do not manufacture continuity with “therefore”, “however” or a repeated topic label.
Keep consistent terms and explicit referents so that the reader can follow the
argument without consulting internal notes.

For a connected section or manuscript, use the existing Story Spine to track the
opening question, what prior work establishes, the paper's supported answer and
what that answer changes. Compare the introduction's promises with the actual
results and discussion; revise a promise or disclose an unanswered part when
evidence falls short. A contribution may clarify an established account's scope
or resolve a consequential comparison. Do not invent novelty to fill a gap slot.

Trace different kinds of reasoning to their actual basis. Reported source facts
need inspected source locations; this study's findings need its materials and
analysis outputs. An original synthesis or interpretation needs inspectable
premises and an explained inferential step, not an identical conclusion in a
cited paper. Distinguish that reasoning from the source author's conclusion and
from a hypothesis requiring new evidence. Reuse existing claim types and records;
do not create a second argument register or display internal maps by default.

### Literature review tied to the paper

For a manuscript's literature review/related work, reuse its research question,
central argument and scope before choosing themes. The section should explain
what existing evidence lets this paper assume, question or investigate. A missing
research question may permit a provisional source synthesis, but not invented
project positioning; ask for the missing focus when it determines the argument.
A section request does not by itself commission a systematic review or new search.

Develop the consequential comparisons beyond an author/topic inventory. Select
the details that explain the inference: what a source argues or finds, how its
evidence supports that statement, and what context or limitation changes its
relevance here. Compare studies or interpretations on a shared question using
their actual constructs, designs, texts, populations or time horizons as relevant.
Explain what each result answers about the shared question before treating
different findings as agreement or contradiction. Studies can jointly clarify
which outcome or condition has evidence even when their effect sizes cannot be
pooled or ranked. State that supported relation; neither "the studies differ"
nor "more research is needed" explains it. Differences in setting or design may
limit a comparison without explaining why its results differ. Do not fill
unreported methods or mechanisms
from expectations, treat overlapping samples as independent confirmation, or turn
abstract-only access into a claim of full-paper appraisal.

Connect the resulting synthesis to a concrete choice in this paper: a construct
definition, theoretical expectation, comparison, design decision or unresolved
question. "This is relevant to our topic" is insufficient without that connection.
Give the supported answer to the section's question alongside the specific
uncertainty that changes its reach. If further work is warranted, explain which
unresolved claim it would distinguish and why that matters here; a generic call
for larger samples, more controls or longer follow-up is not the synthesis.
Do not replace an author's settled conclusion during a language-only edit. A list of
estimators, datasets or robustness checks does not by itself explain a substantive
contribution. Likewise, saying an estimate is not new or a dataset cannot identify
a mechanism does not replace explaining what the cited evidence establishes.
Keep competing explanations and limits that constrain the proposed contribution.
An unmeasured outcome is a gap in the inspected corpus, not proof that no prior
research exists. The evidence may support adopting or refining an existing account
rather than claiming novelty. These are analytical decisions, not a fixed
paragraph template, a study-count quota or a demand for a mechanism everywhere.

Use boundary reviews, feasibility decisions and analysis plans as drafting inputs,
not ready-made literature-review prose. Preserve consequential inferential limits
and methodological debates, but keep detailed implementation/reporting rules in
the section that needs them. The reader should understand the literature's actual
findings and unresolved question without reconstructing them from statements about
what this paper will not claim. A review may motivate a design; that motivation
must not crowd out the evidence it is supposed to synthesize.

When comparing estimates, explain whether their outcomes, populations, periods
and estimands permit the proposed comparison. A numerical ordering alone cannot
establish why studies differ. If the available sources do not support that
comparison, distinguish their questions and preserve the uncertainty rather than
inventing a reconciliation. For a supplied section, check available surrounding
definitions before treating an unexplained term as absent from the whole paper.

### Citation coverage and explanatory notes

Apply `references/citation-risk-policy.md` throughout the requested text,
including background, definitions and footnotes, not just the central claims.
Add inspected, claim-matching support where it is needed; citation coverage is
not a target number of references. Do not fabricate a source or a detail to make
a paragraph appear more complete. Keep unsupported assertions visibly unresolved
or narrow them to the available evidence.

Use an explanatory footnote/endnote when a useful qualification, term distinction,
historical aside or secondary detail would interrupt the main argument. Keep the
main claim, the evidence needed to assess it and consequential inferential limits
in the body. A note must not conceal a contradiction or missing support. Distinguish
explanatory notes from a venue's bibliographic note system: both may need source
citations, and neither exempts its factual claims from checking.

Make the body understandable on its own. A concept needed to follow the argument
belongs in the body; a secondary naming distinction or source-specific detail may
belong in a note. When such a detail matters for the intended reader, supply its
supported explanation instead of merely leaving a technical label unexplained.
Track a note's substantive assertions to their own passages, not automatically
to the nearest body citation. Do not invent extra content to force a footnote.

Follow the requested format and venue's note rules; use Markdown footnotes only
when the deliverable supports them. Preserve existing note identifiers where
possible, resolve every marker to its definition, avoid duplicate definitions
and check citations inside notes. If notes are forbidden, incorporate the useful
explanation concisely in the permitted form. Do not add notes without a reader
need, invent page locators, or use notes to evade the requested length limit.

### Review and completion

Read the complete requested unit for flow and depth: can the reader follow the
argument without reconstructing missing steps? For related work, inspect the
source comparisons and their specific connection to the paper. Check citation
coverage in background as well as analysis, and note placement and references
when notes are used. Revise the demonstrated defect; do not append these internal
checks as boilerplate to a requested passage.

Keep two review conclusions distinct: whether the statements are supported, and
whether the complete unit explains and connects them clearly. A source-accurate
author list can still fail depth/coherence; fluent prose can still overclaim.
After a meaning-bearing edit, recheck the affected claim and source location as
well as the revised flow. Do not mark the unit complete with a known missing
explanation, unsupported bridge or unresolved substantive note presented as fact.

Check the delivered text against the requested length and format, as well as its
claims. Use the user's counting rule. If none is specified, count words for an
English word limit; for a Chinese character limit, count non-whitespace Unicode
characters in the prose, including punctuation and digits, excluding standalone
source-anchor citations. Keep that convention consistent during drafting and
review. Citation strings, headings and editorial notes must not pad a short
paragraph. Check the actual final text rather than estimating from its appearance;
after editing, recount the changed unit. Return only the paragraph when that is
the requested format; an internal length check needs no extra checklist or count.
If evidence cannot support the requested length, report the gap.

Check the requested unit and verify concrete repairs. Use
`references/methods/claim-review.md` for formal review loops, preserving
configured minima, issue lineage and required independent review. A clean
review needs no invented defect. Missing evidence or an exhausted budget
cannot establish readiness. Report unmet criteria, continue supported work
and preserve preview/approval/CAS for registered writes.

## Proposal / Opening Report — Research Proposal Writing

Use `templates/research-proposal-template.md` for `proposal/research_proposal.md`.
Adapt to the actual brief and language, including 开题报告. A thesis committee
needs a feasible contribution, a funder needs deliverables and a registered
report needs explicit design and analysis commitments.

Connect the problem and literature gap to theory, questions or propositions,
the expected contribution and a justified design. Include sampling, instruments,
analysis, ethics, data access and management, risks, milestones and alternatives.
State what evidence would change the prediction. Distinguish prior findings
from anticipated outcomes. Mark missing sources, permissions, sample rationale
or institutional requirements as gaps. An opening report does not establish
preregistration, approval or completed research.

---

## F1 — Outline

Use `templates/manuscript-outline.md` for `manuscript/outline.md`.
Give each section a purpose and evidence commitment. Match the venue and
paper type. Align planned findings with the analysis or qualitative argument.

## F2 — Single section

For B4, D2 and F2 edit the selected section of the same manuscript version.
Preserve adjacent text. Verify citations for comparisons with prior work
(B4) and document actual permissions for ethics statements (D2).
A section edit alone cannot complete F3.

## F3 — Full draft

Use `templates/manuscript-skeleton.md` for structure. Reconcile section
drafts with the same manuscript version. Make sampling, access, sources,
procedures and reflexivity auditable. For qualitative work distinguish
participants' accounts from themes and interpretation. Put the discussion
and supported interpretations in the draft. For separate files or formal
F3 follow `references/methods/interpretation.md`. Explain inapplicable items.

## F4 — Claim–Evidence Map

Use Record support in `references/evidence-ledger-contract.md` for each
central claim, including the abstract and discussion. Use one map entry per
claim with all locations in `templates/claim-evidence-map.md`. Preserve its
headers and IDs. Keep distinct source locations in separate CSV rows.

## F5 — Figures & Tables Plan

Use one inventory in `templates/figures-tables-plan.md`. Link displays to
the same data revision, claim and in-text references. Check table totals,
rounding, reference groups, adjustment and weighting. Distinguish missing
values from zero. Check scales, intervals, labels, transformations and final
legibility. Use text alternatives and more than color alone. Trace qualitative
illustrations to the source. Report what was actually generated and inspected.

## F6 — Abstract & Title Optimization (Indexing / SEO / Reviewer Scanning)

**Definition of done**
- Title reflects: construct + setting + method + contribution (as appropriate)
- Abstract includes: problem, gap, method, main result(s), implication
- Keywords reflect both author terms and common index terms (without stuffing)

Write into: `manuscript/meta_optimization.md`.

For venue-specific work, use `references/stage-H-submission.md` to distinguish
verified requirements from local profile advice. Apply the actual article type,
word limit and keyword rules. Unverified conventions are suggestions, not gates.

### Title

Represent the question or supported contribution with recognizable field terms.
Include context or method when it changes what the reader should expect. Choose
length, punctuation, question form and abbreviations for clarity and the actual
venue; there is no universal fifteen-word ceiling or preferred title formula.
Do not imply causality, novelty or broader applicability than the paper supports.
A request for one title does not require alternatives or a visible checklist.

### Abstract

Make the paper's question, approach, supported answer and significance clear to
its intended reader. An empirical abstract usually needs the study design and
specific findings; a theoretical paper needs its argument and contribution, and
a proposal must distinguish plans from completed work. Select the details that
let the reader understand and assess this paper. Do not force empirical methods
or results into other article types.

Use structured headings only where requested or required. Choose an opening that
communicates something specific; an accurate “This paper examines…” is acceptable.
Avoid generic importance claims used only to make the opening sound impressive.
Keep technical terms consistent and explain those the intended reader needs.
Follow the venue's citation policy rather than assuming abstracts never cite.

Compare the finished abstract with the current manuscript, not an earlier draft:
question, constructs, sample, findings, numbers, uncertainty and inference strength
must agree. Recheck affected claims when results change. An earlier abstract can
be a working draft; its drafting order is not a completion criterion.

### Keywords and optional metadata

Choose accurate search terms, including title terms when useful. Broader, narrower,
method and domain terms are options, not a required mixture. Use controlled
vocabularies and counts when the target venue requires them or they aid discovery;
do not invent a controlled term or exclude a key construct just to avoid overlap.

Only include submission metadata when requested. Reuse verified author details,
funding, data availability, conflicts, acknowledgments and AI-use information;
unknown fields remain unknown. Do not assign authorship or infer disclosures.
Completion of a title/abstract task is separate from submission readiness.
