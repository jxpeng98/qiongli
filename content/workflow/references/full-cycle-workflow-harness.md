# Paper coverage and lifecycle review

For a single paper type read **Coverage by paper type**. Use **Lifecycle
checkpoints and decisions** only for whole-project planning or gate review. A local edit
does not initiate a lifecycle pass.

## Coverage by paper type

These are recommended starting points for submission readiness. Apply actual
protocol and venue requirements. L/M coursework and dissertation tasks retain
their rubric and chapter requirements.


| Capability | Empirical | Qualitative | Systematic Review | Methods | Theory |
|---|---|---|---|---|---|
| Framing (RQ + contribution) | Required | Required | Required | Required | Required |
| Theoretical framing / gap | Optional | Required | Optional | Optional | Required |
| Search + screening artifacts | Optional | Optional | Required | Optional | Optional |
| Extraction + quality appraisal | Optional | Optional | Required | Optional | Optional |
| Study design + analysis plan | Required | Required | Optional | Required | Optional |
| Data readiness (sampling + instruments + evidence plan) | Required | Required | Optional | Recommended | Optional |
| Ethics + governance | Required | Required | Optional | Optional | Optional |
| Synthesis / meta-analysis | Optional | Optional | Required | Optional | Optional |
| Manuscript drafting | Required | Required | Required | Required | Required |
| Compliance checks | Required | Required | Required | Required | Required |
| Submission + revision kit | Required | Required | Required | Required | Required |
| Proofread & de-AI | Required | Required | Required | Required | Required |
| Code/repro support | Recommended | Optional | Optional | Required | Optional |

Common work covers A1, A2, A5, F1, F3–F6, G3, G4 and H1. Use G1 except
for PRISMA work (G2). Include J1/J2 for AI-assisted work. Recommend J3/J4
and H3/H4 before submission. H2 follows actual feedback. For guideline selection
see `references/stage-G-compliance.md`. Except for systematic reviews, use
B2, B6 and B4 for the literature component.

| Paper type | Additions and conditions |
|---|---|
| `empirical` | A1_5, C1, C2 if needed, C3, C3_5, C4, I3 and applicable D1–D3. Recommend I4 and use I5–I8 for core code contributions. |
| `qualitative` | A1_5 may use sensitizing concepts, plus A3, A4, C1, C1_5, C2–C4 and applicable D1–D3. Consider I4 for reproducible transcript or coding exports. |
| `systematic-review` | B1 or B1_5/B2/B3 with screening, extraction and appraisal. E1, E3_5, E5 and E2/E3 if pooling. E4 when applicable. |
| `methods` | A1_5, A3, C1, C3, C3_5 and C4 where applicable. Usually I5–I8, plus I4 and I3 for reproducible data assembly. |
| `theory` | A3 and A4. Use C if empirical or archival validation warrants it. |

## Lifecycle checkpoints and decisions

### Required state files

Every lifecycle pass must read the current research state before recommending a
next task. If an expected file is missing, the lifecycle status must record the
gap instead of assuming the content exists.

- `context/research_state.md`
- `context/decision_log.md`
- `context/boundary_review.md`
- `context/stage_handoff.md`
- `evidence/claim-evidence-ledger.csv`

### Gate decisions

Each checkpoint reports one gate decision:

- `not_started`: no evidence shows that the checkpoint has begun.
- `blocked_missing_artifact`: a required artifact is absent or unreadable.
- `blocked_unresolved_boundary`: a locked decision, non-goal, evidence
  threshold, or claim-strength boundary is missing.
- `blocked_unresolved_judge`: H3 or H4 found a major or fatal issue that
  remains open.
- `ready_for_agent`: prerequisites are present and the next task can be
  assigned if `run_agents: true`.
- `ready_for_human_review`: machine or role checks are complete, but a human
  decision is needed before proceeding.
- `passed`: required artifacts and drift checks are satisfied.
- `reopened_by_revisit_trigger`: new evidence or feedback invalidated an
  earlier decision and a prior stage must be revisited.

### Checkpoint evidence

| Checkpoint | Main tasks | Required proof |
|---|---|---|
| Idea lock | `A1`, `A2`, `A4`, `A5` | research question, contribution, boundary review, initial venue assumptions |
| Evidence base | `B1`, `B2`, `B3`, `B6` | search plan, search log, dedup log, retrieval manifest, literature map |
| Design and data | `C1`, `C3`, `C4`, optional `I3-I8` | study design, variable or construct spec, data plan, analysis or reproducibility status |
| Manuscript build | `F1-F6` | outline, draft, claim-evidence map, figures or tables plan |
| Compliance and proofread | `G1-G4`, `J1-J4` | reporting checklist, cross-section integrity, tone and proofread reports |
| Strong judge | `H3`, `H4` | peer review simulation and fatal flaw analysis |
| Journal fit | `H5` | ranked journal fit report with evidence-based recommendation |
| Feedback loop | `H2`, `H2_5` | response matrix, revision plan, reviewer empathy check |

### Drift checks

The harness must block or warn when downstream work diverges from locked
decisions:

- The manuscript changes the locked research question without a
  `context/decision_log.md` entry.
- Claims in `manuscript/manuscript.md` have no row in
  `evidence/claim-evidence-ledger.csv`.
- A methods, data, or generalizability claim exceeds the current Stage C or
  Stage I evidence status.
- A journal recommendation ignores limitations, fatal flaws, reporting gaps, or
  the current maturity of the manuscript.
- H3 or H4 reports a major or fatal issue while lifecycle status still says the
  project is submission-ready.
- A revision promise has no source artifact, feasibility note, or stage reopen
  decision.
- A role output omits locked non-goals, evidence thresholds, or claim-strength
  boundaries from `context/boundary_review.md`.

### Strong judge rule

The strong judge is a gate, not a coauthor. It may return only:

- `pass`
- `revise`
- `block_submission`
- `reopen_stage`

Every strong judge decision must identify the affected claim or artifact, the
evidence basis, missing artifact if any, required revision, stage to reopen if
blocked, and whether an existing journal recommendation remains valid.

The strong judge must not draft manuscript text, invent reviewer comments,
recommend a venue without reading the H5 report, or override a locked decision
without a revisit trigger.

### H5 journal fit readiness

H5 is ready only when the lifecycle package includes a manuscript draft or
structured sections, contribution statement, methods or evidence design
summary, claim-evidence map, limitations or fatal flaw status, and venue
profile evidence. If these inputs are missing, write the gap and block any
best-journal claim.
