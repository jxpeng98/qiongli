# Assess threats to the intended inference

Optional subject check · `skills/C_design/robustness-planner.md` (economics). Apply only the relevant checks from an installed overlay.

## C1_5 · Compare rival explanations

For each consequential rival, explain how it could generate the same finding.
Consider alternative mechanisms, confounding, reverse timing, measurement or
selection artifacts. In interpretive work, compare alternative readings,
sources and incentives to report the event differently.

| Rival and mechanism | Divergent prediction | Evidence or design contrast | Remaining ambiguity | Consequence |
|---|---|---|---|---|

For example, if more productive teams adopt a tool earlier, a cross-sectional
difference may reflect selection. Inspect pre-adoption outcomes and timing.
If those records are unavailable, narrow the claim and keep the rival open.

Trace design controls to C1, planned tests to C3 or C3_5, and unresolved
limitations to F3. Preserve a credible rival even when no test is feasible.

### Formal outputs

- For formal C1_5, `RivalHypotheses`: write `RESEARCH/[topic]/design/rival_hypotheses.md`.

## C3_5 · Predefine checks and interpretation

### Gate And Method-Pack Robustness

For formal C3_5, use Q1 and Q4 from `standards/quality-gate-contract.yaml` to
connect checks to validity and reproducibility. Retain the active domain
profile's selected `method_templates[*].required_diagnostics`. If a selected
method has no matching template, record that gap in
`RESEARCH/[topic]/design/validity-threat-matrix.md` instead of inventing required
diagnostics or claiming the method gate is complete.

### Link threats, checks and interpretation

For each consequential threat, specify why it matters, what available evidence
could examine it, the check's assumptions and whether it changes the estimand,
sample, measurement, uncertainty or interpretation. A check that needs unavailable
data remains unavailable. More controls, a different estimator or an instrument
cannot repair identification without a defensible argument for its assumptions.

For qualitative work, choose procedures compatible with the analytic tradition
and source access: for example, inspect disconfirming material, compare available
accounts, or trace how reflexive memos informed interpretation. Do not make
independent double-coding, agreement coefficients, member checking or saturation
universal requirements. Preserve them when the selected method/protocol requires
them, and explain any conflict rather than silently discarding it.

Prioritize checks by the consequence of the threat, then feasibility. Retain all
explicitly required checks; do not add or drop checks to reach a generic quota.
Pre-specify what patterns would narrow, challenge or leave a claim unresolved.
Interpret magnitude, uncertainty and meaning; stable signs or p-values across
many variants do not establish robustness by themselves. Do not hide a failed
check, treat an unrun check as passed or upgrade a claim because a variant looks
more favorable. Post-result changes need a dated rationale and an accurate label.

### Formal outputs

For formal `RobustnessPlan`, write
`RESEARCH/[topic]/design/robustness_plan.md` through preview/approval/CAS. Preserve
the table below; the criterion may describe uncertainty or unresolved outcomes,
rather than forcing an unsupported binary judgment. A narrow question can return
advice in chat without claiming C3_5 completion.

```markdown
# Robustness / Sensitivity Plan

## Threat Inventory
| Threat | Severity | Source | Addressed by |
|--------|---------|--------|--------------|

## Robustness Checks
| # | Threat | Check | Changes | Pass/Fail Criterion | Priority |
|---|--------|-------|---------|---------------------|----------|

## Sensitivity Analyses
| Method | Parameter | Threshold |
|--------|-----------|-----------|

## Interpretation Rules
Describe the claim consequences, assumptions and unresolved outcomes for each check.

## Reporting Commitment
Identify where every planned result, failure, unrun check and deviation will be reported.
```

Separate findings, interpretations and implications. Do not invent citations,
data, sample sizes, results or reviewer comments. Apply
`references/academic-output-rubric.md` to scholarly prose.

### Method Diagnostics

Produce or consume `RESEARCH/[topic]/design/method-diagnostic-report.md` and
`RESEARCH/[topic]/design/validity-threat-matrix.md` for formal choices affecting
inference, measurement or analysis. Cover construct validity, internal validity,
external validity, statistical conclusion validity, measurement validity,
data leakage, missingness, confounding and selection bias; explain inapplicable items.
Insufficient method details remain explicit gaps.
