# From an idea to a researchable question

## Academic Idea Funnel

For brainstorming, competing topics or an open-ended `/find-gap`, triage ideas before starting formal Stage A work. Reuse the settled choice for a defined question. For a formal record, propose `RESEARCH/[topic]/context/idea_funnel.md` using `templates/idea-funnel.md` through the approved write path. The Academic Idea Funnel is the structured record of idea discovery before boundary locking: it ranks candidate ideas, names the recommended idea, states the core claim, research question, candidate gap, contribution type, evidence plan, weakest assumption, rival explanation, reviewer risk, `next_stage_recommendation`, and `boundary_review_handoff`.

Use `context/idea_funnel.md` to decide which idea is worth turning into `A1`, `A2`, `A4`, or `A5` artifacts. Then use `context/boundary_review.md` to lock the selected idea's scholarly boundaries, especially claim strength, evidence threshold, generalizability, method validity, and venue risk. The funnel may recommend narrowing or rejecting an idea before a boundary review is needed.

### Candidate Idea Triage

For broad topics, compare at least two candidate ideas unless the user's artifacts already settle the choice. Each candidate should record:

- one-sentence idea
- paper type fit
- candidate gap
- contribution type
- evidence needed
- feasibility
- novelty risk
- reviewer risk
- triage decision: keep, revise, or reject

## Academic Grill Loop

The Academic Grill Loop is Qiongli's academic idea discovery and boundary-critique adaptation of the grill-me interaction pattern. It is not a generic grill-me clone: the loop must convert a broad topic or early idea into a defensible scholarly choice by testing claim strength, evidence threshold, rival explanations, feasibility, venue expectations, and generalizability.

Credit: the interaction pattern is inspired by Matt Pocock's `grill-me` skill at `https://github.com/mattpocock/skills/blob/main/skills/productivity/grill-me/SKILL.md`. Qiongli changes the substance of the loop for academic work: questions are paper-type aware, evidence-bound, reviewer-sensitive, and recorded as reusable research constraints.

Use the Academic Grill Loop when the user is brainstorming, selecting among research ideas, starting Stage A, running `/find-gap`, or entering a later stage with an idea whose academic boundary is still unclear. The loop is:

1. Inspect artifacts first: `research_state`, `decision_log`, RQ, contribution, gap analysis, design, claim map, and handoff notes.
2. Choose the smallest scholarly uncertainty that would most change the idea, claim, method, or venue position.
3. Ask one scholarly question at a time.
4. Provide a recommended answer with academic rationale, expected evidence basis, claim-strength implication, reviewer or venue consequence, and confidence.
5. Record the answer as a boundary decision, including what would force the idea to narrow or be revisited.

For Stage A idea-discovery, prefer questions that move from "interesting topic" to "publishable research idea":

- What evidence would make this idea answerable in one paper?
- Which population, setting, time period, or corpus is out of scope?
- Which construct definition makes the idea testable or interpretable?
- What contribution type is primary, and which adjacent contribution is not being claimed?
- Who would cite this work if it succeeds, and why would they care?

## Stage-Aware Grill Contract

Use stage-aware grill as Qiongli's cross-platform academic judgment layer. The
same contract applies across chat, IDE, CLI, and portable skill installs.

Inspect the relevant boundary when any condition below applies. Ask a light
automatic grill question only if the request and existing evidence do not settle
a consequential decision; uncertainty words alone do not require an interview:

- a stage starts with vague or underdefined academic scope
- a stage handoff contains open risks, stale decisions, or unresolved reviewer
  concerns
- a central claim, method, evidence threshold, analysis decision, submission
  promise, or presentation claim changes
- the user expresses uncertainty or asks for judgment, for example "not sure",
  "help me decide", "不知道怎么做", "不确定", or "帮我判断"

Run a deep grill when the user explicitly asks to be grilled, stress-tested,
challenged, reviewed like Reviewer 2, or checked for fatal flaws. Deep grill
continues the one-question loop until the key decision is resolved, blocked on
external information, or deliberately carried forward as an open issue.

Every grill question must:

- inspect existing artifacts before asking
- ask one blocking academic question at a time
- include a recommended answer with academic rationale
- state the likely evidence basis, claim-strength implication, reviewer or venue
  consequence, and confidence
- record the decision or unresolved issue for downstream stages

### Stage-Specific Grill Lenses

- Stage A: scope, contribution, claim strength, audience, and venue fit
- Stage B: search bias, classic-paper deference, synthesis logic, rival
  literatures, and inclusion/exclusion risk
- Stage C: identification, measurement validity, rival hypotheses, data
  feasibility, and power or sensitivity logic
- Stage D: participant risk, privacy, consent clarity, governance, and dual-use
  risk
- Stage E: heterogeneity, publication bias, pooling defensibility, null cases,
  and contradictory evidence
- Stage F: claim-evidence alignment, causal language, interpretation depth,
  alternative explanations, and limitation specificity
- Stage G: reporting completeness, logical transitions, tone calibration, and
  checklist compliance
- Stage J: AI-trace risk, human scholarly voice, citation originality, and final
  proofread integrity
- Stage H: reviewer empathy, response tone, impossible requests, contradictions
  introduced by revisions, and fatal flaw exposure
- Stage I: estimand-to-code traceability, data lineage, diagnostic coverage,
  reproducibility, computational assumptions, and analysis artifact outputs
- Stage K: audience fit, claim compression, visual evidence integrity, slide
  narrative, and unsupported simplification

## Cross-Stage Grill Memory

Grill decisions and unresolved issues must survive stage boundaries. Use:

- `RESEARCH/[topic]/context/boundary_review.md` for locked scholarly boundaries
- `RESEARCH/[topic]/context/decision_log.md` for resolved grill decisions and
  rejected alternatives
- `RESEARCH/[topic]/context/stage_handoff.md` for open grill issues, assumptions
  passed forward, and revisit triggers
- `RESEARCH/[topic]/review/self_critique_log.md` for issue lineage across review
  rounds

Downstream stages must inspect these artifacts before asking a new grill
question. If a prior issue remains open, the downstream stage must resolve it,
carry it forward, or explicitly mark why it is no longer relevant.

## Method

1. Map the task to an academic boundary dimension from `standards/boundary-review-contract.yaml`.
2. Inspect existing artifacts before asking the user. If the boundary is already settled, reuse it and continue the requested work without a new question or interview. Formal tasks record the decision in their required artifact.
3. Choose the next blocking question. Prefer the question whose answer would most change the research question, claim strength, evidence threshold, method validity, or submission position.
4. Ask exactly one user-facing question.
5. Include a recommended answer with:
   - academic rationale
   - expected evidence basis
   - claim-strength implication
   - likely reviewer or venue consequence
   - confidence
6. Record the answer in `context/boundary_review.md`.
7. Preserve the boundary between finding, interpretation, and implication when the question affects writing claims.
8. Preserve rival explanations, null cases, contradictory evidence, or trustworthiness risks when the question affects design or synthesis.
9. Sync locked decisions into `context/decision_log.md`; sync unresolved risks into `context/stage_handoff.md`.

## Downstream Continuation

After the user answers a boundary question, write or update `context/boundary_review.md` and continue within the locked boundary for the current task. Later Qiongli skills must treat that artifact as a constraint:

- They may narrow scope, claim strength, evidence thresholds, method commitments, code/data decisions, or submission/presentation promises.
- They must not broaden a locked boundary without adding a new `revisit_trigger`, the new evidence or user decision that justifies the change, and the affected downstream artifacts.
- When a later task conflicts with the boundary review, ask the smallest necessary follow-up question before continuing.

### Formal outputs

For broad-topic brainstorms, first write `RESEARCH/[topic]/context/idea_funnel.md` using `templates/idea-funnel.md`.

The idea funnel artifact must include:

- source prompt and existing artifacts checked
- Candidate Idea Triage
- recommended research idea
- core claim, research question, candidate gap, and contribution type
- evidence plan
- weakest assumption and rival risk
- reviewer and venue fit
- next_stage_recommendation
- boundary_review_handoff

After the idea is selected or narrowed, write `RESEARCH/[topic]/context/boundary_review.md` using `templates/boundary-review.md`.

The artifact must include:

- scholarly decision context
- artifacts checked before asking the user
- one-question academic loop
- academic boundary map
- claim strength and evidence threshold
- rival explanations and counterevidence
- validity or trustworthiness risk
- generalizability limit
- venue or reviewer risk
- locked decision
- revisit trigger
- downstream sync targets
