# Estimate effects and examine missing results

## E2 · Align estimands, direction and precision

### Step 1: Input Harmonization
- Read the `ExtractionTable` to gather the reported statistics ($N$, Means, SDs, proportions, $t$-values, $F$-values, exact $p$-values).
- Read the `VariableSpec` to ensure standard mapping of outcomes and treatments.

### Step 2: Family Selection
Select the appropriate effect size family based on the research question:
- **d-family (Standardized Mean Differences):** Cohen's $d$, Hedges' $g$. Used for continuous outcomes comparing two groups.
- **r-family (Correlations):** Pearson's $r$, partial correlations. Used for continuous predictors and continuous outcomes.
- **OR/RR-family:** Odds Ratios, Risk Ratios. Used for dichotomous outcomes.

### Step 3: Calculation & Conversion
For each finding:
1. Apply the primary calculation formula if complete descriptives (Mean, SD, N) are available.
2. If descriptives are missing, apply exact-test conversions (e.g., $t$ to $d$, $F(1, df)$ to $d$).
3. If only $p$-values are given, back-calculate using conservative assumptions (e.g., assuming the $p$-value represents the upper bound).
4. Apply sample size corrections (e.g., converting Cohen's $d$ to Hedges' $g$ for small samples).
5. Always compute the standard error ($SE$) of the effect size.

### Step 4: Directional Alignment
- Ensure that the algebraic sign (+/-) of the effect size is consistent across all studies (e.g., positive = "treatment is better"). Document the alignment logic.

### Step 5: Table and Code Generation
Produce the markdown `effect_size_table.md`.
Optionally, emit a Python or R script reproducing the exact calculation logic using `scipy.stats` or `metafor`.

### Formal outputs

- `EffectSizeTable`: write `RESEARCH/[topic]/effect_size_table.md`.
- `AnalysisCode`: write `RESEARCH/[topic]/analysis/effect_size_calc.py`.

## E3_5 · Missing results

Use `references/stage-E-synthesis.md` for the decision. Compare the registered outcomes, completed reports, protocols and included studies before selecting a statistical check. Separate missing studies from selective reporting within a study.

Consider an informative funnel plot or asymmetry test only for a suitable number of comparable, independent estimates with variation in precision. Justify the chosen scale, test, dependence handling and model. Examine alternative explanations such as heterogeneity, differing study designs and small-study effects. Low power or a null test cannot exclude bias.

Report the relevant estimate and uncertainty, sensitivity to plausible missing results, and what changes in the conclusion. Treat selection models or trim-and-fill as assumption-dependent sensitivity analyses. Do not label their output the true corrected effect. When testing is unsuitable, explain why and provide a source-based assessment in `synthesis/publication_bias.md`.
