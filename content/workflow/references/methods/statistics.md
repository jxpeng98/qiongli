# Fit a model and report diagnostics

Optional subject check · `skills/I_code/stats-engine.md` (installed statistics overlay). Apply only the relevant checks from an installed overlay.

## Choose the analysis by question

Start with the analysis plan and data structure. Identify the estimand,
measurement scale, sampling and assignment units, time order, dependence and
missingness. State what would invalidate the interpretation.

| Aim | Decision that changes the analysis |
|---|---|
| Compare groups | Pairing, clustering, repeats, scale and distribution govern comparison and uncertainty. |
| Explain an association | Match the response and link, address nonlinearity, confounding and dependence, and state which contrast is estimated. |
| Estimate a causal effect | Explain the assignment mechanism, target population, counterfactual and identification assumptions before choosing an estimator. |
| Predict | Split by deployment unit and time, prevent leakage in preprocessing and tuning, and compare held-out performance with a baseline. |
| Model repeated observations | Check serial dependence, trends, unit effects and time-varying composition. |
| Pool studies | Follow E2–E4 in `references/stage-E-synthesis.md` for comparability, dependence and heterogeneity. |

## Check the chosen method

Use the relevant `skills/domain-profiles/[domain].yaml` entry for assumptions,
`method_templates[*].required_diagnostics`, `failure_modes`, `required_artifacts`
and `minimum_report_fields`. Keep agreed protocol requirements. A missing
template is a gap. Do not apply unrelated domain defaults.

Check convergence, residual structure, sample construction, sensitivity and
uncertainty where relevant. Separate observed diagnostics from planned,
unavailable and inapplicable checks. Explain any changed inference and report
estimates on an interpretable scale with units, intervals and denominators.

## Common Pitfalls (Cross-Domain)

| Pitfall | Impact | Fix |
|---------|--------|-----|
| Reporting only p-values | Low reproducibility | Always report effect size + CI |
| Unplanned multiplicity | Misstated error rates or selective inference | Define the testing family and justified control, or label exploration |
| Ignoring nested data | Misestimated uncertainty, often too small | Account for assignment/sampling and dependence with a justified model or variance estimator |
| Inappropriate adjustment | Biased causal estimate, including from colliders | Justify the adjustment set causally; pre-treatment timing alone is insufficient |
| Ignoring missing-data uncertainty | Biased estimates or overstated precision | Justify complete-case, likelihood or multiple-imputation assumptions and sensitivity |
| Confusing OR with RR | Misleading magnitude | Report the actual effect scale; derive risks only with the needed baseline and model assumptions |

## Minimal report format (`analysis/stats_report.md`)

```markdown
# Statistical Report

## Data
- N:
- Missingness:
- Domain:

## Method selection rationale
- Goal:
- Data structure:
- Selected model(s):

## Models
- Primary:
- Alternatives/robustness:

## Results
| Outcome | Effect | Uncertainty | Interpretation |
|---|---:|---|---|

## Diagnostics
- Domain-specific checks:

## Robustness
- Sensitivity analyses:

## Caveats
```

### Formal outputs

- `StatsReport`: write `RESEARCH/[topic]/analysis/stats_report.md`.
