# Using Agent Skills

For Qiongli 2, follow the
[installation guide](cli-2x.md#install-and-upgrade-bundled-content), then start a
new Host session and check the tools actually available.

## Ask for the research task

Try “Read this paper and explain its findings and evidence limits,” “Build a
literature review from these sources,” or “Summarize this completed stage with
sources and changes.” A narrow request loads the relevant guidance; having a
project does not start the entire lifecycle. J2 polish preserves numbers,
citations, terminology and causal limits.

Design guidance follows the study's method and agreed protocol. There is no
fixed quota of papers, rival explanations or robustness checks. State the decision you need, the available material
and any requirements that must stay in force. Formal deliverables still require
their evidence and checks; a preregistration draft is not a registered study.
If you use an older build, update the CLI and refresh the Plugin.

## Three research entries

Codex and DeepSeek Harness (DSH) offer three research entries for automatic
selection. Describe your task naturally or use the Codex names below.

| Entry | Use it to | Example |
|---|---|---|
| `$qiongli` | Apply research principles to a specific task | “Revise this discussion without overstating causality.” |
| `$qiongli-paper` | Define the contribution and milestone criteria | “What evidence would make this question answerable by June?” |
| `$qiongli-paper-read` | Check a claim against the original material | “Does Table 2 support the effect size in my abstract?” |

You can still invoke the other 18 shortcuts manually, including
`$qiongli-lit-review` and `$qiongli-stage-close`. They can appear in the picker.
The main Skill can use their workflows directly for a natural-language request.
The [internal index](/reference/skills) groups tasks into 20 research scenarios.
The selected card points to specific methods when further detail is needed.
All 82 names resolve in complete packages. Claude uses the same guidance
through its main Skill. The independent `no-qiongli` entry is for reply-only requests.

### Select the requested outcome

The main Skill groups 20 shortcuts by eight research decisions. Choose the
requested result within a row.

| Need | Shortcut after `$qiongli-` |
|---|---|
| Goals, theory or research gap | `paper`, `build-framework`, `find-gap` |
| Reading, search or synthesis | `paper-read`, `lit-review`, `synthesize` |
| Study design and ethics | `study-design`, `ethics-check` |
| Analysis code and reproduction | `code-build` |
| Writing, editing and presentation | `academic-write`, `paper-write`, `proofread`, `academic-present` |
| Reporting, submission or review | `compliance-check`, `submission-prep`, `rebuttal` |
| Coursework and degree requirements | `coursework`, `dissertation` |
| Project planning and stage closure | `paper-lifecycle`, `stage-close` |

For example, choose `$qiongli-synthesize` to assess pooling from an extraction
table, or `$qiongli-paper-read` to verify a claim in a supplied abstract.
Neither request starts a systematic review.

### Choose a formal task by deliverable

`references/task-routes.md` groups 76 existing IDs into 30 research tasks.
Describe the result or use the familiar ID. Only the selected variants run.
Check each ID's outputs in `references/workflow-contract.md`. Each keeps
its prerequisites and quality checks.

### Choose what to save

Answer a question or return a passage in chat. For a named file deliver that
file and necessary evidence. For an ordinary draft start with the relevant
row. Update existing records in place. Keep separate files required by a
protocol, tool, institution or explicit request. Formal validation still
checks every required output and prerequisite.

| Task | Ordinary result | When to split or add files |
|---|---|---|
| Reading and export (B2, B5) | Paper notes or BibTeX | Record actual retrieval attempts and bibliography updates. Add comparisons, briefs, RIS or JSON as needed. |
| Design (C1, C3, C3_5, C4) | Put diagnostics and threats in the study design and variable definitions in the analysis plan. | Use existing threat IDs for robustness checks. Keep access limits with the dataset choice and add a management plan for governance, ethics or funding requirements. |
| Synthesis (E5) | Synthesis report | Add a dictionary and codebook for qualitative coding. |
| Writing and exhibits (F3, F5) | Integrate interpretation and discussion in the manuscript. Use one exhibit inventory. | Split out an argument outline for review. Create directories for actual figures or tables. |
| Submission and review (H1, H4, H5, J3) | Start with a checklist. Pair flaws with limits and mitigations. Include citation risks in the overlap review. | Add files and statements for venue or author requirements and JSON for structured venue comparisons. |
| Data and code (I3, I7) | Keep cleaning, run evidence and rerun instructions. | Add a merge plan for joins. Supply profiling, container files or separate documentation for the corresponding work. |
| Coursework and dissertations (L2, L4, M4) | Map outcomes to criteria, citations to evidence and revisions to supervisor comments. | Split records as required by the course, supervisor or institution. |

Across all tasks, 81 paths stay separate, 12 can become sections and 25
depend on the work. A selected task can differ. For example, B2 may need
only a note for a supplied paper while B1 retains its audit trail.
See **Choose saved outputs** in `references/academic-output-rubric.md`
or [preview the plan](../reference/cli.md#draft-output-plan).

### Reuse shared outputs

The 136 output requirements refer to 118 distinct project paths. These are all
13 paths shared by multiple tasks, relative to `RESEARCH/[topic]/`. Update only
the requested material and preserve existing versions, IDs and authors' text.

| Task IDs | Shared paths | What to reuse |
|---|---|---|
| B1, B3 | `search_results.csv`, `dedup_log.csv`, `snowball_log.md` | Append discoveries and identity decisions when tracing citations. |
| B1, B2 | `notes/`, `retrieval_manifest.csv` | Link notes and full text by record ID. Keep each new retrieval attempt, including failures. |
| B1, B2, B5 | `bibliography.bib` | Verify the work's identity and keep its citation key. |
| B1, E5 | `synthesis.md` | Update the synthesis from extracted evidence and state its scope. |
| C1, C3_5 | `design/method-diagnostic-report.md`, `design/validity-threat-matrix.md` | Update affected threats by ID against C3. Save a separate robustness plan and verify actual results independently. |
| B4, D2, F2, F3 | `manuscript/manuscript.md` | Draft related work, ethics and other sections in the same version. F3 reconciles the whole paper. |
| F4, G3 | `manuscript/claims_evidence_map.md` | F4 builds the map and ledger. G3 checks all occurrences by claim ID. Leave the audit open if the map is missing. |
| I1, I2, I3, I7 | `analysis/` | Share the directory. Check scripts, runs and results for each task. A directory alone cannot establish execution. |
| K3, K4 | `presentation/slides.bib` | Reuse K2's slide design and one bibliography. Verify Slidev and Beamer separately. |

### Use field checks and forms on demand

Each focused subject package stands alone. Start with one of the 20 shared
cards. Use the profiles and reviewer checks listed in its `SKILL.md` only when
relevant. Only aliases carrying local checks are included. For example, the
economics-accounting bridge check compares identification and measurement
against the same claim, sample and reporting window. When borrowing a method
from an absent profile, disclose that limit and use its field in
`references/discipline-guidance.md`. Keep the project's subject unchanged.

For example, to code an existing measure, read C3 in `references/methods/variables.md`.
For preregistration, go directly to C5 in the study design stage guide.

For structured work, use only the section for that deliverable. Use E2 in
`templates/synthesis.md` for effect sizes or Letter in `templates/revision.md`
for a reviewer response. Shared forms keep separate project files such as
`revision/response_matrix.md` and `revision/response_letter.md`.

| Material | Where to look under `templates/` |
|---|---|
| Assignment brief, rubric, outline or revision plan | L task in `coursework.md` |
| Chapters, supervisor feedback, milestones or defense | M task in `dissertation.md` |
| Interview, survey or ethics statement | `instruments.md` or `ethics-irb-pack.md` |
| Study quality, risk of bias or GRADE | Study, Result or Certainty in `appraisal.md` |
| Synthesis plan, effects, results or thematic matrix | E1, E2, E3 or E5 in `synthesis.md` |
| Reporting checklist or PRISMA flow | G1 or G2 in `reporting-checklist.md` |
| Method diagnostics, threat matrix or robustness plan | Matching section in `method-diagnostic-report.md` |
| Dataset selection or stewardship | Selection or Management in `data-management-plan.md` |
| Submission files, author declarations or reviewer responses | Matching section in `submission-checklist.md` or `revision.md` |

The Desktop core and focused subject packages group selected templates in `templates/sets/`. Use the Template
index in `skills-core.md` to find the named heading and end marker, then select
the relevant section within them.

To check a statement against a source, use **Verify a claim** in
`references/evidence-ledger-contract.md`. Only use **Record support** when
updating the ledger and **Citation risk** for attribution checks. For a field
question, read the relevant section of `references/discipline-guidance.md`.
A language edit alone needs neither the full review nor a project file.

## Tools and saved changes

| Entry | Boundary |
|---|---|
| Standalone Skills | Use the Host's available tools and authorized materials; do not assume MCP is connected |
| Native Marketplace Plugin | Starts bundled Lite MCP with 15 tools |
| CLI-exported local Plugin | Starts bundled Full MCP with 33 tools; the user retains their Host and model |
| CLI | `qiongli doctor`, `qiongli project` and `qiongli help`; no Python runtime is needed |

Registration and cache verification do not prove that session tools have loaded.
If required MCP tools are missing, check the connection. Continue independent
work supported by available materials, but never imitate tool results or bypass
approval by directly editing a registered project. Writes retain previews,
explicit approval and current revision checks. Stage summaries preserve original
files; any deletion remains the user's own action.

[Graph and research continuity](cli-2x.md#research-graph) · [Task recipes](task-recipes.md)

## Journal fit and pre-submission review

Tell Qiongli which decision you need:

- “I have chosen this journal. Check the requirements for an initial research
  article and suggest changes to this draft.” A5 verifies the applicable rules
  and maps them to manuscript locations and proposed changes.
- “Read this draft and recommend suitable journals.” H5 starts with the paper's
  contribution, methods and evidence, then compares eligibility, readers, costs
  and other constraints that matter to you.
- “Review this manuscript's methods and claims.” H3 provides a critique; H4
  focuses on supported blockers. Neither automatically rewrites or submits it.

Decision-relevant journal rules include their sources, checked dates and article
type/stage. Local profiles help discovery but do not establish current policy.
With only an abstract or unavailable sources, the answer stays provisional and
identifies what is missing. There is no fixed number of recommendations, no
promised acceptance, and no scientific flaw inferred merely from a venue mismatch.

Proposed edits separate presentation and reporting from new analysis, data or
author commitments. You can request a short answer without creating a project;
formal work retains the existing artifacts and write confirmations. Multiple
review lenses in one model are self-review, not independent reviewers. Confidential
journal assignments also depend on that journal's AI-use and confidentiality rules.
