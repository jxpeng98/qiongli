# Stage C — Study Design & Analysis Plan (C1–C5)

This stage converts framing into an executable plan: design choices, measurement, estimands, and pre-specified analysis.

## Canonical outputs (contract paths)

- `C1` → `study_design.md`, `design/method-diagnostic-report.md`, `design/validity-threat-matrix.md`
- `C1_5` → `design/rival_hypotheses.md`
- `C2` → `instruments/`
- `C3` → `analysis_plan.md`, `design/variable_spec.md`
- `C3_5` → `design/robustness_plan.md`, `design/method-diagnostic-report.md`, `design/validity-threat-matrix.md`
- `C4` → `data_management_plan.md`, `design/dataset_plan.md`
- `C5` → `preregistration.md`

## Quality gate focus

- `Q1` (question-to-method alignment) is enforced here: every RQ/hypothesis must map to data + model + outcome, or to setting + evidence source + analytic lens for qualitative work.
- `Q4` (reproducibility baseline): document data lineage, missingness, and analysis decisions.
- Semantic gate report: update `quality-gate-report.md` with `q1_rq_method_alignment`; evidence must anchor each RQ/hypothesis to method, data or setting, outcome or evidence form, measurement or evidence source, estimand or analytic target, and analysis strategy.

## Design judgment contract

Use the three questions in `references/academic-output-rubric.md` at the choices
below. Inspect the available material first; these are decision points, not a
required questionnaire or a fixed sequence.

| What must be decided? | Evidence needed | What can proceed? |
|---|---|---|
| Which claim can this design address? | RQ, intended claim, target population/corpus and actual comparison or interpretive basis | Choose and justify a feasible design. If its central premise is missing, offer a narrower supported option and identify what would enable the requested claim; do not silently change the RQ |
| What are the independent units and usable observations? | Sampling/assignment process, groups, repeated records, exclusions and available material | Specify analysis at the right level. Unknown group allocation or dependence blocks affected inference, while a descriptive inventory or conditional design can proceed |
| Do the measures/sources represent the target? | Construct definition, instrument/source version, collection timing, provenance and usable fields | Map the target to verified measures. Missing measurement blocks that claim; propose a source or measurement revision without assuming it exists |
| Which analysis could answer the question? | Estimand/analytic target, identification or interpretive assumptions, adequacy rationale and relevant threats | Choose a procedure and decisive checks. State what a failed check changes: method, claim scope or feasibility. Do not declare a planned check passed |
| Can the proposed work start? | Access and ethics decisions for this use, resources and approved protocol commitments | Advance authorized work with satisfied prerequisites. A required permission blocks the affected access/collection, while planning and other supported tasks continue |

For a formal design, place these answers in the relevant sections of
`study_design.md` and `analysis_plan.md`, with evidence pointers and unresolved
conditions. Carry the same RQ/decision IDs, variable/source versions, claim limits
and required checks into Stage I/E/F. A complete plan may describe analyses whose
execution is still conditional; report plan completeness and execution readiness
separately. Revisit a choice when its named evidence or assumption changes.

When disciplinary choices matter, select the relevant section through
`references/discipline-guidance.md`. Retain the same C outputs and gates.
Before selecting a statistical model, distinguish sampling, assignment,
measurement and analysis units; repeated observations do not create independent
participants, organizations, sites or biological replicates.

For quantitative plans, name the outcome, population, comparator/exposure,
time horizon and estimand. For interpretive/theoretical work, state the analytic
target, source/corpus boundary and reasoning procedure. Mixed methods also need
the strands' relationship and integration point, with a plan for divergent results.
Document instrument/version provenance, translations and intended-use validity;
a published scale or high reliability coefficient alone does not establish fit.

For effect estimation, classify each proposed adjustment variable by measurement
time and plausible causal role. An author's "baseline" label does not establish
pre-exposure measurement. If exposure may affect the variable, explain how
adjustment changes the total-effect target. A conditional association is not
automatically a direct causal effect; that claim needs additional assumptions.
Neither automatic adjustment nor automatic deletion is justified.
Do not choose controls because they restore significance. Carry the adjustment
rationale and any unresolved timing/identification issue into Stage F, rather
than promoting an adjusted association to the intended effect.

Set exclusions, missingness handling, primary/secondary outcomes, evaluation
splits and stopping rules when applicable before using their results. Distinguish
prespecified, amended and exploratory decisions with their actual timing. Carry
these choices into Stage I and the F methods/results narrative.

Start with the requested decision or deliverable and reuse known project context.
A role supplies a perspective, not extra tasks or authority. A narrow design
question can be answered in chat; formal C tasks retain their canonical outputs,
Q1/Q4 evidence and selected method requirements. Ask only about missing facts that
would change the design, claim, access decision or required deliverable.

Choose methods that support the research question under the actual constraints:

- Justify sampling adequacy for the intended inference. Quantitative work may need
  power, precision, a minimum detectable effect, or an explicit account of a fixed
  dataset and its limits. Do not invent effect sizes, variance or achieved power.
  Qualitative work needs a rationale consistent with its analytic tradition and
  available material; saturation and coding agreement are not universal tests.
  In reflexive thematic analysis, discuss scope, richness, analytic development
  and reflexivity rather than imposing saturation or independent coding agreement.
- Select rivals and robustness checks for consequential threats. There is no
  default count of papers, rivals or checks. State what each check could establish,
  its assumptions, what would change the claim, and what remains unresolved.
  A design label, more controls or stable significance does not establish causality.
- Preserve explicit user/protocol requirements, saved minima, required independent
  review, applicable reporting standards and selected method diagnostics. Do not
  waive them because generic defaults were removed. Mark inapplicable reporting
  items with a reason; missing required evidence remains blocked or incomplete.
- Reuse established ethics/access decisions for the exact proposed use. If required
  permission or review is unresolved, block the affected access, collection or
  analysis; authorized planning can continue. Never infer an exemption or approval.
- Preregistration is required when the agreed protocol or applicable requirement
  says so. Record actual collection, access, analysis and registration status.
  A draft is not a registration; do not backdate or describe examined data as unseen.
  Distinguish pre-specified decisions from later amendments and exploratory work.

Plans describe proposed actions. Execution, project writes and external registration
remain subject to the existing tool availability, scope and preview/approval/CAS
owners. Do not change an approved model, protocol or source data to make a check pass.

Methodological basis: [adjustment and causal targets](https://pmc.ncbi.nlm.nih.gov/articles/PMC2744485/),
[sample-size justification](https://online.ucpress.edu/collabra/article/8/1/33267/120491/Sample-Size-Justification)
and [saturation in thematic analysis](https://uwe-repository.worktribe.com/output/4820803/to-saturate-or-not-to-saturate-questioning-data-saturation-as-a-useful-concept-for-thematic-analysis-and-sample-size-rationales).

---

## C1 — Study Design

**Definition of done**

- Study type justified (experiment / quasi / observational / qualitative / mixed)
- Unit of analysis + sampling frame is clear
- Constructs / sensitizing concepts → measures / evidence sources → data collection procedure is specified
- Case boundaries, setting, and analytic strategy are explicit for qualitative work
- Threats to validity addressed at design time (not only in “limitations”)

Use `templates/study-design.md` to structure `study_design.md`. For each question,
trace the comparison or case logic to sampling, measurement, timing, procedure
and validity threats. Record the limits of transfer to other settings.

For qualitative studies, specify the applicable procedures and their rationale:
- case selection rationale and setting boundaries
- interview / observation / document collection rules
- within-case vs cross-case logic
- reflexivity and memoing plan
- disconfirming-case / rival-interpretation plan

---

## C1_5 — Rival Hypotheses / Alternative Explanations

Goal: identify credible alternative explanations and the limits of distinguishing them.

**Definition of done**
- Consequential rivals grounded in theory or available evidence
- For each rival: how it could produce the pattern, what evidence could distinguish
  it under stated assumptions, and any unresolved limitation

Suggested table: `design/rival_hypotheses.md`

```markdown
| Rival | Mechanism | Observable implication | Design control / test |
|---|---|---|---|
```

---

## C2 — Instruments

Applies to surveys, interviews, coding schemes, rubrics, measurement protocols.

**Definition of done**
- Instrument exists and matches constructs or sensitizing concepts
- Administration protocol (timing, prompts, consent links)
- Versioning plan (if iterative)

Write under: `instruments/` (e.g., `instruments/survey.md`, `instruments/interview_guide.md`).

---

## C3 — Analysis Plan

Specify *before* results stabilize: estimands or analytic targets, models or coding logic, assumptions, missingness/evidence gaps, and inference choices.

**Definition of done**
- Primary estimand(s) or analytic targets clearly defined
- Model family or qualitative analytic procedure specified
- Missing data or evidence-gap strategy specified
- Multiple comparisons / researcher degrees of freedom / rival-interpretation degrees of freedom addressed
- Variable roles, coding, and transformation rules are frozen in `design/variable_spec.md`

Use `templates/analysis-plan.md` for `analysis_plan.md`. Map each target to its
sample, outcome, comparison, timing, uncertainty and sensitivity checks.
Document field definitions separately in `design/variable_spec.md` using
**C3** in `references/methods/variables.md`.

---

## C3_5 — Robustness / Sensitivity Plan

Pre-specify checks linked to the study's actual threats and method assumptions.
For qualitative work, choose compatible procedures such as examining rival
interpretations, deviant cases, reflexive memos or sources that are available.

**Definition of done**
- A prioritized list of robustness checks linked to specific threats
- Interpretation rules for changes in magnitude, uncertainty, meaning or scope;
  unresolved threats are not a pass, and results are not a vote by significance

Write into: `design/robustness_plan.md`.

---

## C4 — Dataset feasibility and data management

**Selecting data.** For each plausible source, compare the dictionary and
access terms to the required population, unit, period, measures and identifiers.
Check sample restrictions, missingness, version changes and known biases. When
linking sources, verify key compatibility, time alignment, linkage permission
and expected losses. Separate demonstrated coverage from unverified promises.

In `design/dataset_plan.md` compare the preferred source and feasible fallback.
Record the source/version, evidence locator, access route and actual status,
cost and delay, use and citation terms, main risk and mitigation. An application
or available catalogue entry alone cannot establish access.

**Managing data.** For a DMP alone, use the study design and applicable ethics, institution and
funder requirements. Inventory formats, volume and sensitivity. Assign a steward,
costs, naming/versioning rules, secure storage, backups, access by role and a
verified retention and destruction policy. Mark unknown obligations as gaps.
Apply FAIR through metadata, formats, identifiers and a feasible repository,
license and access plan. Respect consent and de-identification limits even when
sharing is requested. Explain restrictions or embargoes and what can be reused.
Use `templates/data-management-plan.md`. For a formal C4 deliver both `data_management_plan.md` and `design/dataset_plan.md`.
Include transcript, audio or document handling where relevant. Check D3 before sharing.

## C5 — Preregistration Draft

Use `templates/preregistration-template.md` with the design, analysis plan and
questions or hypotheses. First record collection dates, who examined which data,
prior analyses and outstanding ethics/access decisions. Seeing outcomes before
fitting a model still counts as prior knowledge. State the impact on confirmatory
claims. Never backdate a draft or assume data were unseen.

Distinguish primary, secondary and exploratory aims. Map each to measures or
qualitative evidence, sampling and stopping rationale, analysis and interpretation.
Specify applicable exclusions, transformations, missingness, multiplicity,
diagnostics and sensitivity checks. Preserve protocol commitments and review.
Keep the original plan and date each change with its reason and timing relative
to data inspection. Check registry format and timing or label the draft generic
and compliance unverified. Distinguish draft, submitted and registered states.
Only a verified record establishes a registration ID or timestamp. Registration
requires separate authorization and confers no ethics or access permission.

C5 uses `preregistration.md`. Preserve actual timestamps, prior analyses and consent limits.
