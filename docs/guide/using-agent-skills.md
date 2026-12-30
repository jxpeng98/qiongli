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
All 82 names resolve in full packages. Focused packages keep aliases that carry
subject-specific checks. Claude uses the same guidance
through its main Skill. The independent `no-qiongli` entry is for reply-only requests.

For example, to code an existing measure, read C3 in `references/methods/variables.md`.
For preregistration, go directly to C5 in the study design stage guide.
Desktop core groups related templates in `templates/sets/`. Look up the template
by name in the Template index in `skills-core.md`. Use only the text between
its heading and end marker. Project output paths stay the same.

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
