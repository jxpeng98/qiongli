# Stage E — Evidence Synthesis / Meta-analysis (E1–E5)

This stage produces defensible synthesis: narrative, qualitative, and/or quantitative pooling.

See the selected task in `references/workflow-contract.md` for formal outputs.

## Quality gate focus

- `Q2` (claim-evidence traceability): synthesis statements must map back to extracted evidence.
- `Q4` (reproducibility baseline): analytic choices and transformations are documented.

## Synthesis decisions

Use the three questions in `references/academic-output-rubric.md` for each
outcome/theme with materially different evidence. Reuse extraction and appraisal;
read the source when a discrepancy affects the decision.

| What must be decided? | Evidence needed | What can proceed? |
|---|---|---|
| Which evidence belongs in this synthesis? | Review question, eligibility, study/report/cohort IDs, extracted findings and source locators | Build the eligible inventory. Resolve duplicate or overlapping reports before treating rows as independent; unreviewed candidates remain separate |
| Can these findings answer one question together? | Construct/outcome, population, comparison, time point, effect scale or qualitative context | Justify pooling, separate compatible subsets, or choose narrative/qualitative synthesis. Neither a low I² nor a requested pooled answer supplies comparability |
| Can the chosen analysis be executed? | Required estimates and uncertainty, transformations, dependency handling, method specification and available tool | Run and check the analysis only with sufficient inputs. Missing variance can block weighted pooling while a bounded synthesis of reported estimates proceeds; do not fill it from study size alone |
| How strong is the conclusion? | Actual results, source appraisal, missing evidence, sensitivity findings and contradictory cases | State the finding and its limits. Missing appraisal leaves the affected certainty assessment unresolved; narrative synthesis retains the same evidence limits |
| What can writing inherit? | Outcome-to-study mapping, executed output or source excerpt, decision rationale and unresolved gaps | Pass only verified results and supported interpretations to F. Preserve excluded/subset evidence and failed assumptions; a plan is not a result |

Record selected outcomes, method choices and continuation conditions in
`meta_analysis_plan.md` for E1; record actual evidence and limits in the selected
E outputs. A narrow explanation needs no full review scaffold. Use the existing
decision log for consequential changes and the handoff for downstream conditions.
For changed inputs, use **Re-review after a source change** in
`references/evidence-verification.md` to carry the comparison through dependent
summary claims and actual manuscript uses, retaining prior versions and reviews.

## Carry source identities into substantive synthesis

Reuse B2's reading matrix/summary and the existing synthesis matrix. For each
material conclusion, retain its project claim ID and the contributing note/claim
IDs, citekeys, study/report identity, inspected source version and exact anchors
in the existing claim, evidence and source fields. Note-local IDs stay qualified
by their note. Preserve partial access and unresolved identity conflicts.

Organize each comparison around the current paper's question: what outcome or
relationship needs explaining, which findings can inform it, and what remains
unanswered. Compare the actual design, population, measure, time point, magnitude
and uncertainty or qualitative context that matter to that inference. Explain
how those differences limit agreement, conflict or transfer to this project;
do not substitute a sequence of author summaries or invent a mechanism for depth.
Keep incompatible outcomes separate rather than declaring a contradiction.

In the narrative, distinguish source findings from the writer's synthesis and
the project's proposed use. A cross-paper inference needs its own claim identity
and inspectable premises. Carry contrary evidence, absent appraisals and access
gaps alongside supporting evidence. Multiple notes, reports or versions of one
study are not independent corroboration; mention counts do not establish certainty.
Pass the supported wording and these dependencies to F, including background and
explanatory notes. Apply Stage F's prose and explanation checks to the actual LR.

## Check comparability before combining

Preserve study/report/cohort identity, outcome definition, time point, effect
direction and scale. Record transformations with their inputs and source anchors.
Shared controls, repeated outcomes and overlapping samples require an explicit
dependence strategy; extra rows are not extra independent studies.

Choose pooling from the question and substantive/design compatibility, not an
I² threshold alone. A random-effects model does not repair incomparable studies.
Report uncertainty and heterogeneity at the level the data support; very few
studies limit both estimation and diagnostic power. Narrative synthesis should
compare magnitude, context, design and bias, not count significant p-values.

Keep study-level risk of bias, reporting completeness and outcome-level certainty
separate. Select appraisal/ certainty frameworks appropriate to the question;
GRADE is not a mandatory score for every discipline or qualitative synthesis.
For qualitative work, preserve the analytic tradition and source/interpretation
trail. Mixed-method synthesis must explain integration and unresolved divergence.
Carry exclusions, dependence, uncertainty and contradictory findings into Stage F.

For quantitative synthesis, consult the applicable methods in
[Cochrane Handbook Chapter 10](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10).

---

## E1 — Synthesis Strategy / Meta-analysis Plan

Use E1 in `templates/synthesis.md`. Justify the approach and fallback by
outcome before extraction. Keep the same units and exclusions through E2/E3.
Label any change and its timing relative to the results.

## E2 — Effect Size Table (Pool-ready)

Use E2 in `templates/synthesis.md`. Match direction, unit, time and reference
group to the estimand. Justify the measure and any small-sample correction.
Keep dependence across arms and repeated outcomes explicit. Save calculation
code when requested. A threshold such as `p < .05` cannot supply an exact
effect, direction or standard error.

For a symmetric normal-based 95% interval on the analysis scale,
`SE ≈ (upper - lower) / (2 * 1.96)`. Check the level, construction and scale
first. Ratios often require logs. A t-based interval needs the relevant
critical value and degrees of freedom. If recovery is unjustified, leave
uncertainty missing and record the consequence for pooling.

---

## E3 — Meta-analysis Execution & Write-up

Use E3 in `templates/synthesis.md`. Reconcile estimates and exclusions with
the E2 rows. Carry supported magnitudes into F3. A model specification or a
failed run cannot supply a result.

## E3_5 — Publication Bias / Missing-Results Bias

Compare registrations, protocols and reports to distinguish missing studies
from missing outcomes. Check independence, variation in precision, scale,
heterogeneity and other small-study effects before testing asymmetry.
If a test is unsuitable, explain why and assess the source evidence.

Record uncertainty and the impact on conclusions in `synthesis/publication_bias.md`.
Asymmetry alone cannot prove bias, a null test cannot rule it out and
trim-and-fill cannot recover known truth.

## E4 — Study appraisal and certainty

Use the agreed instrument and edition. Distinguish reporting completeness,
bias in a particular result and certainty across studies for each outcome.

- In the Study or Result section of `templates/appraisal.md`, retain study IDs,
  outcome and time, source anchors and reasons by domain. Check selection,
  allocation or confounding, deviations, measurement, missing data and selective
  reporting. Preserve unknowns, disagreements and required independent appraisal.
  Do not collapse unlike instruments into one numerical score.
- For qualitative evidence check sampling rationale, reflexivity, analytic
  transparency, disconfirming cases and grounding in the source material.
- In `grade_sof.md` use Certainty in `templates/appraisal.md`. State the
  starting certainty, risk of bias, inconsistency, indirectness, imprecision,
  publication bias and the reasons for each change, including any upgrade.

---

## E5 — Integrated Synthesis (Narrative + Quant)

Reuse the B1 matrix and `synthesis.md` when scope and evidence match. Use E5
in `templates/synthesis.md` to link conclusions to extraction and appraisal.
Recheck affected themes when evidence changes and carry limits into F3.

### Qualitative coding

Start with the actual passages, their context, case and locator. Assign initial
codes and definitions using the agreed analytic tradition. Compare similar and
contradictory cases, merge redundant codes and document revisions. Explain how
themes answer the question and where the account fails. Preserve participants’
own words with permission, distinguishing quotations from interpretation.

Use `synthesis/qualitative_data_dictionary.md` for groups, segments, constructs
and coding conventions. In `synthesis/thematic_codebook.md` give each theme's
definition, boundaries, subthemes and anchored examples.
