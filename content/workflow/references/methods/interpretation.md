# Interpret study results and write the discussion

In an economics package with an installed subject overlay,
apply only the subject checks in `skills/F_writing/analysis-interpreter.md` when relevant.

## F3 · What does the observed result support?

### Establish what the result says

For quantitative work, verify the estimate, metric, units, direction, denominator,
comparison, time window and available uncertainty against the actual output.
Check relevant assumptions and robustness results, distinguishing performed from
planned analyses. Do not infer a p-value, confidence interval or power calculation
from the label "significant" or from sample size alone.

For qualitative work, inspect the source episodes/quotes, context, case boundaries,
analytic procedure and counterevidence. Describe prevalence or coding agreement
only when recorded and appropriate to that procedure. Evidence breadth is not
established by counting excerpts as independent participants.

For synthesis, retain contributing-study identities, exclusions/dependence,
appraisal and uncertainty. An aggregate conclusion cannot exceed those sources.

### Choose the supported interpretation

| Observed situation | Decision and permitted result |
|---|---|
| Estimate with documented uncertainty | Report magnitude and precision on the actual scale; see *How large is the effect in context?* for a supported practical translation |
| Estimate without usable uncertainty | Explain the reported value and identify the missing input; do not invent precision or significance |
| Association with an untested causal mechanism | State the association; a proposed mechanism remains an explicit hypothesis, linked to its basis |
| Imprecise or null finding | Describe the compatible range and inferential limit; use a practical/equivalence margin only if justified and actually assessed |
| Theme grounded in contextual evidence | Explain the analytic pattern with source anchors; retain differing cases and the tradition's limits |
| Conflicting or failed sensitivity result | Show how the claim changes and what remains unresolved; a significance vote cannot settle it |
| Changed upstream result or source | Recheck dependent interpretations and name affected prose/tables before reusing them |

Mechanisms, rivals, boundary conditions and implications are useful when they
help answer the requested question and have a basis. They are not a mandatory
ladder for every finding. A supported descriptive interpretation is complete for
that purpose. Do not add a theory, negative case, citation or managerial
recommendation merely to fill an example structure.

### Write and check the requested unit

Keep the observation, supported interpretation and possible implication distinct.
Place consequential limitations beside the claim they limit. Compare with prior
work only when its actual finding and context are available; mark a needed
comparison as unresolved rather than inventing one.

Before returning the text, check its central claims against the current sources,
its consistency with inherited decisions, and any unresolved contradiction. Use
`references/academic-output-rubric.md`. Report the supported result and the exact
claim/action awaiting evidence; continue independent supported drafting.

## How large is the effect in context?

### Decide which translation is justified

| What must be decided? | Evidence needed | What can proceed? |
|---|---|---|
| What does one unit mean? | Outcome/exposure units, scaling, transformations, contrast and model link | Explain the estimate on its stated scale. Resolve ambiguous standardization or log/link interpretation before converting |
| Can we express it in original units? | Required SDs, reference values or model predictions, with their source and applicable population | Calculate and check the conversion, retaining inputs and assumptions. Otherwise report the original scale and name the missing input |
| Can relative effects become absolute effects? | Compatible baseline risk/rate, time horizon, effect definition and required model assumptions | Show an explicitly conditional translation. OR, RR and HR are distinct; do not substitute one for another or invent a baseline |
| Is the magnitude practically meaningful? | A justified threshold or genuinely comparable prior estimates, with source/context | Compare with that basis and uncertainty. Without it, describe magnitude and leave practical importance unresolved; no universal small/medium/large cutoff |
| What does an imprecise/null estimate allow? | Available interval and its method, plus a justified decision margin if used | Explain the range compatible with the analysis. Do not declare equivalence, absence of effect or achieved power from a nonsignificant result |

For example, a standardized coefficient alone does not establish a percentage
change in the outcome. Record missing scaling information rather than borrowing
numbers from a writing example. A unit conversion can clarify size without
establishing a causal effect or policy recommendation.

### Calculate only supported quantities

Use an available, appropriate tool for a requested calculation and retain its
inputs, formula/implementation, result and assumptions. Check units, direction,
rounding and uncertainty propagation before using it in prose. Preserve the
reported interval type and level; do not relabel a credible interval or create a
95% confidence interval when its necessary inputs are absent.

For subgroup or interaction results, use the relevant conditional contrast and
its uncertainty. A difference in significance between groups does not itself
establish a difference between their effects. For null findings, any precision
or sensitivity analysis needs its actual design and assumptions; do not infer
power from the observed effect.

The [Cochrane effect-measure guidance](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-06)
is a primary reference when those intervention measures apply. The selected
model's parameterization and source output govern other translations.

## What does it change?

Use **Result-to-claim decisions** in `references/stage-F-writing.md`. Reuse the
current results and inherited claim limits; a changed upstream source requires
checking dependent interpretations before drafting. The structure below is an
aid for the requested discussion, not a quota of mechanisms or recommendations.

### Step 1: Build the Story Spine
Map the principal findings to the core narrative using a structured spine:
1. **The Core Answer:** A direct, concise answer to the main research question based on the findings.
2. **The Contextualization:** How these findings compare, contrast, or add nuance to the existing literature.
3. **The 'So What' (Theoretical Implications):** How the findings change our understanding of the phenomenon or theoretical model.
4. **Practical implications, when supported:** What the findings imply for a specified use, with its assumptions and limits.

### Step 2: Draft the Opening Paragraph
- Start strong by restating the primary aim of the study.
- Provide the clearest, most direct answer to the research question without repeating statistical details or raw data.
- State the "bottom line" conclusion upfront.

### Step 3: Draft the Interpretation and Comparison
- Dedicate paragraphs to each major finding or theme.
- Interpret the supported pattern and consequential alternatives. An untested explanation remains a hypothesis; a descriptive finding need not establish a mechanism.
- Compare with the actual available literature. Preserve unresolved disagreement and mark missing comparison evidence rather than inventing a source or explanation.

### Step 4: Draft the Implications
- Separate theoretical implications from practical/managerial implications.
- Ensure all claims are strictly tied to the empirical evidence presented in the Results section.

### Step 5: Integration and Tone Check
- Review the draft to ensure a balanced, scholarly tone. Avoid hyperbolic language (e.g., "proves," "solves").
- Output the discussion draft to `manuscript/discussion.md`.
- Output the structural mapping to `manuscript/discussion_story_spine.md`.

### Formal outputs

- `DiscussionDraft`: write `RESEARCH/[topic]/manuscript/discussion.md`.
- `StorySpine`: write `RESEARCH/[topic]/manuscript/discussion_story_spine.md`.
