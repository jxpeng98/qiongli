# Evaluate threats to the manuscript

## H4 · Identify blockers

Follow `references/stage-H-submission.md` for severity, applicable sources, review
permission and formal write boundaries. Use its criteria for the actual article
type and design; no minimum flaw count or universal rejection thresholds.

1. Check the central claims against the design, analysis or argument and available
   evidence. Trace contradictions through the manuscript and supplements before
   declaring a finding. A concern about an assumption is not proof it fails.
2. Check the chosen venue's eligibility and applicable requirements. Separate a
   venue mismatch from scientific invalidity. Flexible initial formatting,
   nonapplicable declarations and restricted data must not become automatic flaws.
3. Test the strongest supported objections. Consider defensible methodological
   choices and counterevidence. Distinguish missing reporting from work demonstrably
   not done; neither missing data access nor an unexplained omission proves misconduct.
4. Classify actual findings as `fatal`, `major` or `minor` using the shared severity
   definitions. State the affected claim or submission requirement and consequence.
   Unknown checks remain unresolved rather than automatically fatal.
5. Propose the smallest adequate remedy. A wording fix is sufficient only if the
   retained claim is supported; narrowing a claim may require changes throughout
   the paper. New experiments, reanalysis, approval or target changes remain
   explicit work/decisions, not silently completed tasks.

Use only relevant checks, for example:

| Concern | Evidence needed before classifying it |
|---|---|
| Claim/design mismatch | Exact claim plus the design's justified inferential limits |
| Unsupported result | Result/analysis/source discrepancy and effect on the conclusion |
| Missing methodological detail | What cannot be evaluated, where it is absent, and what would clarify it |
| Ethics or access obligation | Applicable obligation and actual status; no approval number invented from a template |
| Out-of-scope article | Official scope/article-type rule and the manuscript's actual contribution |
| Incomplete submission | Applicable stage requirement plus the missing file or unresolved fact |
| Reproducibility concern | Needed evidence/steps and permitted access conditions; public release is not always required |

### Formal outputs

Formal H4 writes `RESEARCH/[topic]/revision/fatal_flaw_analysis.md`. A focused
answer may stay in chat. Include inspected scope, sources, actual findings and
unresolved checks. Follow the shared contract for central claim-ledger and material
citation-risk updates; apply `references/academic-output-rubric.md`.

| Issue ID | Kind | Location and evidence | Criterion / consequence | Severity | Remedy / new work | Uncertainty |
|---|---|---|---|---|---|---|

Use a scoped recommendation: `Submit`, `Fix-then-submit` or `Do-not-submit`, only
when the necessary checks support it. Otherwise state that readiness is unresolved.
`Submit` means no blocker found within the completed checks, not guaranteed
acceptance or permission to submit. Retain previous IDs and existing BLOCK findings.
Zero findings is valid; never invent flaws, citations, results or reviewer comments.

## Audit limitations and mitigations

### Step 1: Scan for Methodological Vulnerabilities
Analyze the Methods section for standard vulnerabilities:
- **Design:** Cross-sectional vs. longitudinal, observational vs. experimental
- **Data/Sample:** Selection bias, attrition, non-representativeness, sample size
- **Measurement:** Self-report bias, construct validity, recall bias
- **Analytical:** Unobserved confounding, endogeneity, assumptions of statistical models

### Step 2: Extract Specific Claims and Boundary Conditions
- Review the Discussion section.
- Identify the strongest claims made.
- Determine the boundary conditions: *Under what circumstances might these claims not hold true?* (e.g., specific populations, cultural contexts, time periods).

### Step 3: Frame Constructively (The "Flaw-Impact-Mitigation" Structure)
For each identified limitation, structure the audit:
1. **The Flaw:** Explicitly state the limitation.
2. **The Impact:** Explain how this limitation affects the certainty or generalizability of the results. Avoid catastrophic language; use precise, measured terms.
3. **The Mitigation/Justification:** Why is the paper still valuable despite this? Did the authors perform robustness checks? Is it an unavoidable constraint of the field?
4. **Future Directions:** Clearly specify how subsequent studies could overcome this constraint.

### Step 4: Output Generation
Create `revision/limitations_audit.md` to map the limitations, and provide a polished text block in `revision/limitation_mitigations.md` that can be merged back into the manuscript's Discussion/Conclusion section.

### Formal outputs

- `LimitationSection`: write `RESEARCH/[topic]/revision/limitations_audit.md`.
- `MitigationStrategy`: write `RESEARCH/[topic]/revision/limitation_mitigations.md`.
