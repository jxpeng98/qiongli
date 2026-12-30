# Assess threats to the intended inference

In an economics package with an installed subject overlay,
apply only the subject checks in `skills/C_design/robustness-planner.md` when relevant.

## C1_5 · Compare rival explanations

### Step 1: Identify Rival Sources

Consider sources relevant to the focal claim; the categories below are prompts,
not a quota. Record consequential unresolved rivals even when no test is feasible:

| Source | What to Ask | Example |
|--------|-------------|---------|
| **Alternative theories** | What other theoretical framework predicts the same pattern? | SDT vs expectancy theory both predict motivation effects |
| **Confounders** | What unmeasured variable produces a spurious association? | Firm size drives both digital adoption and performance |
| **Reverse causality** | Could the DV cause the IV instead? | Productive workers choose remote work (not reverse) |
| **Methodological artifacts** | Could the pattern be an artifact of measurement, timing, or selection? | Common-method bias in single-source surveys |

For qualitative research, add:
| Source | What to Ask | Example |
|--------|-------------|---------|
| **Alternative framings** | What other interpretive lens would organize the same data differently? | Power lens vs sensemaking lens on the same governance episodes |
| **Informant bias** | Do participants have reasons to present a particular narrative? | Managers emphasize their rationality; employees emphasize constraints |

### Step 2: Construct Each Rival in Detail

For each grounded rival, specify these elements where supported. State unavailable
evidence or an unresolved limitation instead of inventing a discriminating test:

```
Rival R[n]: [name]

Mechanism:       Why this rival would produce the same observed pattern
Observable       What data pattern would look different IF this rival
Implication:     is the true explanation (not the focal hypothesis)
Design Control:  How the study design already addresses this
                 (control variable, fixed effect, matching, case selection)
Empirical Test:  What additional test could distinguish focal from rival
                 (interaction term, instrumental variable, disconfirming case)
```

### Step 3: Build the Rival Comparison Matrix

| ID | Rival | Mechanism | Observable Difference | Design Control | Empirical Test | Status |
|----|-------|-----------|----------------------|----------------|----------------|--------|

Use stable rival IDs. Explain any assumptions needed to distinguish the focal
claim from each rival. A pre-trend test, lagged variable or added control alone
does not rule out an alternative explanation.

### Step 4: Assess Rival Quality

Evaluate each rival against these criteria:

| Criterion | Question | Good Rival | Bad Rival |
|-----------|----------|-----------|-----------|
| **Plausible** | Would a reasonable reviewer propose this? | "Selection effects are common in observational studies" | "Aliens influenced the data" |
| **Informative** | What could distinguish them under stated assumptions? | Feasible evidence or a clearly unresolved limitation | A test is claimed decisive without supporting assumptions |
| **Non-trivial** | Does it challenge the core claim, not a peripheral detail? | Challenges the identification strategy | Questions a control variable's coding |
| **Grounded** | Is there theory or evidence behind the rival? | Cites prior work showing this rival matters | Pure speculation |

> **Anti-pattern**: Listing only statistical threats (heteroskedasticity, non-normality) as "rivals." These are estimation concerns, not rival explanations. Rivals must offer a **different substantive explanation** for the pattern.

### Step 5: Feed Downstream

For the agreed formal scope, propose these links and retain existing write
approval/CAS. Do not silently amend an approved design, run tests or collect data.

- Each rival with a planned test → add to `C3` analysis plan and `C3_5` robustness plan
- Each rival with a design control → verify the control is in `C1` study design
- Each rival without a test → acknowledge explicitly as a limitation in `F3` discussion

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
