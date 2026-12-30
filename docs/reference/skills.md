# Skills guide

> Auto-generated from `content/skills/registry.yaml` by `python3 scripts/generate_skill_docs.py`.
> Edit the registry or the generator, then regenerate this page.

Describe your research task in the Host, or select a visible Qiongli Skill.
In Codex, use `$qiongli` or a shortcut such as `$qiongli-paper-read`.
The shared guidance helps the model choose the relevant work; it does not require
every stage to run. Task IDs identify research activities, not native CLI commands.

Start with one outcome. For example, choose study design for a measurement
question and read only the measurement guide if needed. A question about coding
an existing measure uses the same card and the variable specification guide.
Formal tasks keep their own outputs. A list of possible outputs is not a checklist.

The descriptions and use cases below come from the same registry in both languages.

## 20 research scenarios

| Skill | Outcome | When to use |
|---|---|---|
| `question-refiner` | Frame a research question | Turn an idea or an apparent gap into a question whose answer would change a decision or explanation. |
| `academic-searcher` | Find and screen literature | Find relevant studies or establish a defensible review corpus. Keep a request for a few papers small. |
| `paper-extractor` | Read and compare papers | Explain one paper or compare the mechanisms, methods and findings of several papers. |
| `citation-formatter` | Manage references and citations | Identify the correct work, repair a bibliography or exchange selected records with a reference manager. |
| `study-designer` | Design a study | Choose a design and an analysis that can address the question with the available material. |
| `ethics-irb-helper` | Review ethics and data use | Determine what proposed collection, reuse, disclosure or sharing is supported by the actual approvals. |
| `evidence-synthesizer` | Synthesize evidence | Decide which bodies of evidence can be combined, how and with what certainty. |
| `manuscript-architect` | Write a paper or proposal | Draft only the requested research output, from a proposal to a section or whole manuscript. |
| `reporting-checker` | Check reporting and consistency | Audit a draft against the applicable reporting standard or trace a claim across sections. |
| `submission-packager` | Select a venue and prepare submission | Assess fit or prepare the requested files for the confirmed venue and submission stage. |
| `peer-review-simulation` | Review and respond to reviewers | Critique a manuscript, decide whether a weakness blocks a claim or answer actual reviewer comments. |
| `code-builder` | Prepare data and run analyses | Plan, implement or reproduce the requested analysis with an explicit link from source data to reported outputs. |
| `reproducibility-auditor` | Review code and reproduce results | Audit a computational result, inspect research code or prepare a reproducible handoff. |
| `presentation-planner` | Prepare a talk or defense | Turn a paper into a timed argument, a slide specification or a deck in the requested format. |
| `final-proofreader` | Edit and verify academic prose | Improve scholarly expression, diagnose a problem, check attribution or proofread the final text. |
| `coursework-architect` | Plan and revise coursework | Help the learner interpret an assignment, plan a response or check their draft against the actual rubric. |
| `dissertation-planner` | Manage a thesis or dissertation | Plan a dissertation or help resolve a chapter, supervisory comment, milestone or defense question. |
| `academic-context-maintainer` | Resume or hand off a project | Restore a project decision, hand off work or consolidate an explicitly completed stage. |
| `model-collaborator` | Arrange independent review | Obtain an authorized independent assessment or coordinate a bounded research handoff. |
| `self-critique` | Check evidence and claims | Test a claim, draft or completed analysis against its sources and applicable review criteria. |

::: details Compatibility names (62)

| Previous name | Use | Component |
|---|---|---|
| `contribution-crafter` | `question-refiner` | Contribution Crafter |
| `hypothesis-generator` | `question-refiner` | Hypothesis Generator |
| `theory-mapper` | `question-refiner` | Theory Mapper |
| `gap-analyzer` | `question-refiner` | Gap Analyzer |
| `venue-analyzer` | `submission-packager` | Venue Analyzer |
| `paper-screener` | `academic-searcher` | Paper Screener |
| `citation-snowballer` | `academic-searcher` | Citation Snowballer |
| `fulltext-fetcher` | `paper-extractor` | Full-text Fetcher |
| `concept-extractor` | `academic-searcher` | Concept Extractor |
| `literature-mapper` | `paper-extractor` | Literature Mapper |
| `reference-manager-bridge` | `citation-formatter` | Reference Manager Bridge |
| `rival-hypothesis-designer` | `study-designer` | Rival Hypothesis Designer |
| `robustness-planner` | `study-designer` | Robustness Planner |
| `dataset-finder` | `study-designer` | Dataset Finder |
| `variable-constructor` | `study-designer` | Variable Constructor |
| `data-dictionary-builder` | `study-designer` | Data Dictionary Builder |
| `data-management-plan` | `study-designer` | Data Management Plan |
| `prereg-writer` | `study-designer` | Pre-registration Writer |
| `variable-operationalizer` | `study-designer` | Variable Operationalizer |
| `statement-generator` | `ethics-irb-helper` | Statement Generator |
| `deidentification-planner` | `ethics-irb-helper` | Deidentification Planner |
| `effect-size-calculator` | `evidence-synthesizer` | Effect Size Calculator |
| `quality-assessor` | `evidence-synthesizer` | Quality Assessor |
| `publication-bias-checker` | `evidence-synthesizer` | Publication Bias Checker |
| `qualitative-coding` | `evidence-synthesizer` | Qualitative Coding |
| `proposal-writer` | `manuscript-architect` | Proposal Writer |
| `analysis-interpreter` | `manuscript-architect` | Analysis Interpreter |
| `effect-size-interpreter` | `manuscript-architect` | Effect Size Interpreter |
| `table-generator` | `manuscript-architect` | Table Generator |
| `figure-specifier` | `manuscript-architect` | Figure Specifier |
| `meta-optimizer` | `manuscript-architect` | Meta Optimizer |
| `discussion-writer` | `manuscript-architect` | Discussion Writer |
| `prisma-checker` | `reporting-checker` | PRISMA Checker |
| `tone-normalizer` | `final-proofreader` | Tone Normalizer |
| `rebuttal-assistant` | `peer-review-simulation` | Rebuttal Assistant |
| `fatal-flaw-detector` | `peer-review-simulation` | Fatal Flaw Detector |
| `journal-fit-recommender` | `submission-packager` | Journal Fit Recommender |
| `reviewer-empathy-checker` | `peer-review-simulation` | Reviewer Empathy Checker |
| `credit-taxonomy-helper` | `submission-packager` | CRediT Taxonomy Helper |
| `limitation-auditor` | `peer-review-simulation` | Limitation Auditor |
| `data-cleaning-planner` | `code-builder` | Data Cleaning Planner |
| `data-merge-planner` | `code-builder` | Data Merge Planner |
| `code-specification` | `code-builder` | Code Specification |
| `code-planning` | `code-builder` | Code Planning |
| `code-execution` | `code-builder` | Code Execution |
| `code-review` | `reproducibility-auditor` | Code Review |
| `release-packager` | `reproducibility-auditor` | Release Packager |
| `stats-engine` | `code-builder` | Stats Engine |
| `slide-architect` | `presentation-planner` | Slide Architect |
| `slidev-scholarly-builder` | `presentation-planner` | Slidev Scholarly Builder |
| `beamer-builder` | `presentation-planner` | Beamer Builder |
| `ai-fingerprint-scanner` | `final-proofreader` | AI Fingerprint Scanner |
| `human-voice-rewriter` | `final-proofreader` | Human-Voice Rewriter |
| `similarity-checker` | `final-proofreader` | Similarity Checker |
| `assignment-brief-analyzer` | `coursework-architect` | Assignment Brief Analyzer |
| `rubric-mapper` | `coursework-architect` | Rubric Mapper |
| `coursework-reviser` | `coursework-architect` | Coursework Reviser |
| `chapter-architect` | `dissertation-planner` | Chapter Architect |
| `supervisor-feedback-integrator` | `dissertation-planner` | Supervisor Feedback Integrator |
| `dissertation-readiness-checker` | `dissertation-planner` | Dissertation Readiness Checker |
| `metadata-enricher` | `citation-formatter` | Metadata Enricher |
| `boundary-interviewer` | `question-refiner` | Boundary Interviewer |

:::

## Subject guidance

Describe the field, method and protocol in your request. The Host can read relevant
bundled profiles; the 1.x `--domain` switch is not a native 2.x CLI option.
Profiles guide the work, but do not establish evidence or current journal policy.

The bundled `references/discipline-guidance.md` selects focused guides for
economics/finance/accounting, business/society/policy, education/psychology, health/biomedicine,
computing/engineering, environment/spatial research and humanities/language/law.
They organize common questions, methods, evidence and delivery checks across A–M,
and load only when relevant. These guides do not add runtime subject IDs or Host entries.

Available profiles:

- `accounting`
- `biomedical`
- `business-management`
- `cs-ai`
- `ecology-environmental`
- `economics`
- `education`
- `epidemiology`
- `finance`
- `geoeconomics`
- `political-economy`
- `political-science`
- `psychology`

## Continue

Use [task examples](/guide/task-recipes), [the CLI guide](/guide/cli-2x) or
[collaboration guidance](/advanced/agent-skill-collaboration).
For changes to the framework, see [Extend Qiongli](/advanced/extend-qiongli).
