# Stage I — Research Code Support (I1–I9)

This stage makes the computational parts reproducible: implementation, pipelines, audits, and cross-model review.

See the selected task in `references/workflow-contract.md` for formal outputs.

## Quality gate focus

- `Q4` (reproducibility baseline) is the primary gate in this stage.
- Semantic gate report: update `quality-gate-report.md` with `q4_reproducibility_baseline`; evidence must anchor data lineage, code entrypoints, commands, environment, outputs, seeds, and rerun limits.

---

## I1–I2 · Implement or reproduce an analysis

I1, I2, I3 and I7 share `analysis/`. Keep separate run locators and outcomes.
A populated directory cannot establish execution or reproduction.

Start with the estimand, method, inputs, reported results and environment.
Use the project's language and dependencies when feasible. Consult only
the applicable `skills/domain-profiles/[domain].yaml` entries for libraries,
diagnostics and visualization guidance.

- For a standard analysis, match the estimator and options to the design,
  then verify the input schema, missingness and dependence assumptions.
- For a custom algorithm, map the equations to code and check against a
  known case or reference implementation before interpreting the output.
- For reproduction, reconcile sample construction, preprocessing, estimators
  and uncertainty with the original. Report discrepancies and the tolerance
  used to compare results. Label synthetic checks separately.

Keep input versions, exclusions, joins and derived columns traceable to
manuscript tables and figures. Record dependencies, seeds, rerun commands
and the observed checks. For the selected `method_templates[*].required_artifacts`,
address `failure_modes` in the reproducibility audit when applicable. Report
which diagnostics remain untested.

## Academic Analysis Code

For I3 use `references/methods/data-preparation.md`. Keep raw inputs immutable.
Preserve dataset lineage, analysis partitions and timing through transformations.
Match the approved estimand and analysis plan. Keep analysis scripts readable.
Avoid unrelated service layers or controllers.

For a formal package choose the relevant sections of `references/methods/code-delivery.md`.

- I5 fixes the specification, input schema, invariants and edge cases.
- I6 records the tasks, dependencies and checkpoints.
- I7 implements, tests, profiles and documents the analysis. Keep an entrypoint,
  synthetic checks, environment information and rerun instructions. Preserve
  failed runs. Distinguish code written, tests passed and empirical replication.

Keep machine-readable results, model diagnostics, robustness checks and
manuscript-facing outputs linked to the exact data, code, command, environment
and exit status. Generate tables from recorded results with the same sample,
units and claim IDs. Label exploration and assumptions. An exploratory run
cannot support a formal claim without specification, plan, execution and review.

## I4 and I8 — Audit and review

Use I4 of `references/methods/code-review.md` for reproduction evidence or
I8 for method fidelity, inferential validity, leakage and blocking findings.
Reuse the same revision and run records where applicable. A successful
rerun cannot establish method fidelity. Static review cannot prove a rerun.
Distinguish substantive threats from cleanup. Cite actual code and artifacts.

## I9 — Reproducible release package

In `release/` include authorized files, execution order, dependency lock,
relative paths, seeds, access steps and a rerun command. Document reuse terms,
citation metadata, outputs, available checksums and the scope of actual reruns.
Label synthetic fixtures. Test in a clean environment where possible and report
differences. Check for credentials, restricted data and private identifiers.
Local assembly does not authorize redistribution or establish publication.

## Review ownership

Keep the user's configured Host and model. Use
`skills/Z_cross_cutting/model-collaborator.md` for requested/required independent
review when authorized tools are available. Assign roles by the bounded task,
not vendor stereotypes. Same-agent review is self-review; if independence is
required and unavailable, report that remaining gap instead of simulating it.
