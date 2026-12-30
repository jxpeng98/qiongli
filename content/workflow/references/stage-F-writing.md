# Stage F — Manuscript Writing (F1–F6)

This stage turns artifacts into a publishable narrative: outline → draft → claims/evidence → figures/tables → abstract/title.

For F1–F6 use the selected output row in `references/workflow-contract.md`.
A proposal or opening report has its own section below and no separate task ID.

## Quality gate focus

- `Q1` (question-to-method alignment): intro/method/results must answer the same RQ(s).
- `Q2` (claim-evidence traceability): enforced via `F4` and `G3`.
- Semantic gate report: update `quality-gate-report.md` with `q2_claim_evidence_traceability`; evidence must anchor central claims to the claim-evidence ledger, source notes, analysis outputs, citations, or explicit gap notes.

## Writing Harness Contract

This shared contract applies to Stage F workflows, skill cards and role prompts.
It specifies the result and boundaries; the active model chooses how to reach it.
Formal task outputs and Q1/Q2 gates above remain required for the selected task.
A direct paragraph answer does not require the full artifact set or a gate report.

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

Check for mainline drift, unsupported claims, contradictions and logic jumps.
Keep findings, interpretations and implications distinct. Match analytical
depth to the section's purpose. Preserve planned versus performed methods and
confirmatory versus exploratory status. Account for deviations, missingness,
contradictory cases and null results. Never infer measurement from a study label.

Use F3 in `references/methods/interpretation.md` for inference and practical
magnitude. Keep premises and objections inspectable for theoretical arguments,
source readings for humanities and actual integration for mixed methods.

### Review and completion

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

Use `templates/manuscript-skeleton.md` for structure. Reconcile existing
sections with the discussion and its Story Spine. Make sampling, access,
data sources, procedures and any researcher reflexivity auditable.
In qualitative work distinguish participants' accounts, anchored themes and
the author's interpretation.
Explain tensions, alternative explanations, validity threats and the limits
of the argument. Carry interpretation and practical effect notes into the
discussion. State when an output is inapplicable rather than inventing values.

## F4 — Claim–Evidence Map

Map major claims including the abstract and discussion. Use
`templates/claim-evidence-map.md` for `manuscript/claims_evidence_map.md`.
Retain its exact headers, IDs, evidence pointers and distinct citation keys.
Reconcile each claim with Record support in `references/evidence-ledger-contract.md`.

## F5 — Figures & Tables Plan

Use `templates/figures-tables-plan.md` for `manuscript/figures_tables_plan.md`.
Give each display a stable ID, reader question, source locator, claim and caption.

- **Tables** in `manuscript/tables/` support precise comparisons. Define the
  sample, units, denominator, missingness, reference categories, adjustment,
  weights or clustering and uncertainty. Distinguish missing values from zeros.
- **Figures** in `manuscript/figures/` show patterns or mechanisms. Check axis
  scales, intervals and transformations. Pair color with labels or shapes.
  Inspect readability at final size and include a text alternative. For
  qualitative work, trace cases and quotations to the source.
- Reconcile totals, rounding, direction, order, sample and references with
  the text. Report whether the display is planned, generated or inspected.
  Preserve input version, script and parameters when available.

---

## F6 — Abstract & Title Optimization (Indexing / SEO / Reviewer Scanning)

**Definition of done**
- Title reflects: construct + setting + method + contribution (as appropriate)
- Abstract includes: problem, gap, method, main result(s), implication
- Keywords reflect both author terms and common index terms (without stuffing)

Write into: `manuscript/meta_optimization.md`.
