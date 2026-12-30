---
description: "Build research analysis code from a paper description or a named method."
---

# Build or check research code

$ARGUMENTS

Use `references/stage-I-code.md` for the requested focus. Reuse the current
analysis decisions. For a narrow fix, change only affected code, run
meaningful checks and report what remains untested. A topic selects context.

## Command options

`/code-build [method]` accepts `--topic`, `--domain`, `--paper` and `--tier`
(`standard` for library methods or `advanced` for implementation from equations).
Respect the applicable domain profile. Infer omitted `--focus` from the request.

| Focus | Task | Focus | Task |
|---|---|---|---|
| `implementation` | I1 | `reproduction` | I2 |
| `data_pipeline` | I3 | `reproducibility_audit` | I4 |
| `code_specification` | I5 | `code_planning` | I6 |
| `execution_performance` | I7 | `code_review` | I8 |

For a full implementation or `--focus full` follow I5 → I6 → I7 → I8.
Preserve approved decisions and the stage-specific JSON contracts.
Use `--triad` at I8 only with an authorized independent reviewer.
I9 packages a release on request. Redistribution requires separate authority.

For `--only-target` load the existing structured artifact, verify the target
and rerun only that scope. Use a local ID for one stage or repeat qualified
targets for full mode, e.g. `--only-target I5:decision-1 --only-target I8:P1-01`.
Report stale or unknown IDs without expanding the run.

## Academic Boundary Review Trigger

Before I5/I6, use `references/methods/research-boundaries.md` if data lineage,
leakage, assumptions or reproducibility would change claim strength or the
evidence threshold. Keep test fixtures distinct from empirical results.
