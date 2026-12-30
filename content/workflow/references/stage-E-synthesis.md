# Stage E — Evidence Synthesis / Meta-analysis (E1–E5)

This stage produces defensible synthesis: narrative, qualitative, and/or quantitative pooling.

## Canonical outputs (contract paths)

- `E1` → `meta_analysis_plan.md`
- `E2` → `effect_size_table.md`
- `E3` → `meta_analysis_results.md`
- `E3_5` → `synthesis/publication_bias.md`
- `E4` → `grade_sof.md`
- `E5` → `synthesis.md`, `synthesis/qualitative_data_dictionary.md`, `synthesis/thematic_codebook.md`

Supporting artifact (core for transparency):
- `synthesis_matrix.md`
- `synthesis/qualitative_data_dictionary.md` and `synthesis/thematic_codebook.md` when the synthesis includes qualitative evidence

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
If a corrected source changes eligibility, scale or uncertainty, recheck the
affected estimate and conclusion before reusing its table, claim or prose.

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

**Definition of done**
- For each outcome: choose synthesis type and justify (pool vs narrative vs qualitative)
- Pre-specify effect measure(s), model(s), heterogeneity handling, and sensitivity plan
- Document exclusion rules for pooling (e.g., incomparable measures)

Minimum structure: `meta_analysis_plan.md`

```markdown
# Meta-analysis / Synthesis Plan

## Outcomes & synthesis choice
| Outcome | Synthesis type | Rationale |
|---|---|---|

## Effect measures
- Primary:
- Conversions / standardizations:

## Model
- Fixed vs random:
- Estimator:

## Heterogeneity
- Metrics (I², τ²):
- Subgroup / moderators (if any):

## Sensitivity / robustness
- Leave-one-out:
- Influence diagnostics:
- Alternative priors/models:

## Missing-results bias
- Planned checks (E3_5):
```

---

## E2 — Effect Size Table (Pool-ready)

**Definition of done**
- One row per study × outcome (or per comparison arm)
- Effect size + uncertainty computed or derivable
- Clear mapping to the source paper section/table/figure

Recommended minimal columns: `effect_size_table.md`

```markdown
| study_id | citekey | outcome | effect_type | effect | se_or_ci | n_treat | n_ctrl | notes | source_location |
|---|---|---|---|---:|---|---:|---:|---|---|
```

Use `templates/effect-size-extraction-table.md`. Align direction, unit, time and
reference group with the estimand. Use an appropriate mean difference, standardized
difference, correlation or risk/odds measure. Record source statistics, formula,
any small-sample correction and the uncertainty calculation. Preserve dependence
across arms and repeated outcomes. Keep `analysis/effect_size_calc.py` when
requested. If inputs are insufficient, document the gap. A threshold such as
`p < .05` cannot supply an exact effect, direction or standard error.

---

## E3 — Meta-analysis Execution & Write-up

**Definition of done**
- Pooled estimates per outcome with uncertainty
- Heterogeneity reported and interpreted
- Sensitivity analyses reported
- Figures/tables referenced (forest plot, etc.) if generated
- If magnitude interpretation will feed the manuscript discussion, key translations can be carried forward into `manuscript/effect_interpretation.md`

Write into: `meta_analysis_results.md`.

Include:
- model choice and rationale
- handling of multi-arm trials / dependency (if applicable)
- decision log for exclusions

---

## E3_5 — Publication Bias / Missing-Results Bias

**Definition of done**
- Missing-results risk is assessed with methods appropriate to the evidence;
  explain when statistical checks are uninformative or inapplicable
- Funnel asymmetry is not proof of publication bias; a nonsignificant test is
  not proof of its absence, and trim-and-fill does not recover known truth

Write into: `synthesis/publication_bias.md`.

Compare protocols, registrations and reports to separate missing studies
from missing outcomes. Justify the scale, model, dependence assumptions and
whether enough independent estimates vary in precision for an asymmetry test.
Consider heterogeneity and other small-study effects. Report uncertainty and
sensitivity of the conclusion. If testing is unsuitable, use source-based
assessment and explain its limits.

---

## E4 — Study appraisal and certainty

Use the agreed instrument and edition. Distinguish reporting completeness,
bias in a particular result and certainty across studies for each outcome.

- In `templates/quality-table.md` or `templates/rob2-table.md`, retain study IDs,
  outcome and time, source anchors and reasons by domain. Check selection,
  allocation or confounding, deviations, measurement, missing data and selective
  reporting. Preserve unknowns, disagreements and required independent appraisal.
  Do not collapse unlike instruments into one numerical score.
- For qualitative evidence check sampling rationale, reflexivity, analytic
  transparency, disconfirming cases and grounding in the source material.
- In `grade_sof.md` use `templates/grade-summary-of-findings.md`. State the
  starting certainty, risk of bias, inconsistency, indirectness, imprecision,
  publication bias and the reasons for each change, including any upgrade.

---

## E5 — Integrated Synthesis (Narrative + Quant)

**Definition of done**
- `synthesis.md` conclusions are supported by extraction + quality tables
- `synthesis_matrix.md` makes the narrative traceable (themes × papers)
- Qualitative synthesis tracks constructs and theme definitions in `synthesis/qualitative_data_dictionary.md` and `synthesis/thematic_codebook.md`
- Limitations and certainty statements are calibrated (avoid overclaim)
- Downstream manuscript drafting can reuse concise interpretation notes from E3/E5 in `manuscript/results_interpretation.md`

### Qualitative coding

Start with the actual passages, their context, case and locator. Assign initial
codes and definitions using the agreed analytic tradition. Compare similar and
contradictory cases, merge redundant codes and document revisions. Explain how
themes answer the question and where the account fails. Preserve participants’
own words with permission, distinguishing quotations from interpretation.

Use `synthesis/qualitative_data_dictionary.md` for groups, segments, constructs
and coding conventions. In `synthesis/thematic_codebook.md` give each theme's
definition, boundaries, subthemes and anchored examples.

Suggested structure: `synthesis.md`

```markdown
# Synthesis

## Included studies overview
- N included:
- Designs:

## Findings by outcome/theme
### Outcome/theme 1
- What the evidence suggests:
- Strength/uncertainty:
- Key supporting studies:

## Heterogeneity & moderators (if relevant)

## Risk of bias / certainty summary

## Implications & gaps
```
