# Discipline-specific decisions

Read only the section matching the field. Add another for a specific mixed
question. Start with the chosen task and the supplied protocol. Use
`skills/domain-profiles/[domain].yaml` only if installed and applicable.
The IDs below identify existing profiles. A missing profile does not grant
access, install a service, change a locked subject or select a different model.
Explain material mismatches before proposing a change. Treat legacy rankings,
numerical cutoffs and table lists as prompts. Honor required diagnostics.

Use the stage guide for shared method and reporting decisions. Keep the
population or corpus, unit, versions, definitions, permissions and remaining
assumptions with the affected claims. The linked sources are starting points
checked on 2026-10-01. Verify the applicable edition, extension, venue and
jurisdiction before relying on a current requirement.

## Economics, finance and accounting · 经金会

Profiles · `economics`, `finance`, `accounting`

- Align announcement, effective date, fiscal period and information available at
  estimation. Trace working papers to the analyzed edition. Keep dataset vintage,
  identifier links, currency, deflators, lags, restatements and sample losses.
- For DID or policy event studies examine anticipation, spillovers, comparison
  cohorts, staggered treatment and effect heterogeneity. A nonsignificant
  pretrend test cannot establish parallel trends. For RD check sorting,
  continuity and bandwidth around the sharp or fuzzy cutoff. Keep inference local.
- For IV justify exclusion and any monotonicity assumption independently of the
  first stage. Check weak-instrument inference. Separate identified from
  calibrated parameters in structural models. Check convergence and sensitivity
  of counterfactuals to assumptions and untargeted moments.
- For portfolios document formation, rebalancing, benchmark, delistings,
  survivorship, stale prices, costs and overlapping returns. Evaluate out of
  sample. In event studies separate announcement response from longer-run
  effects and check confounding events and dependence across firms.
- Trace accrual and text proxies to items, versions, transformations and
  alternative explanations. Neither a proxy nor sentiment establishes intent.
  Report economic magnitude in original units. For restricted data supply
  permitted code and access steps. Check the actual venue's exemption rules.

[AEA data and code policy](https://www.aeaweb.org/journals/data/data-code-policy)

## Business, society and policy · 管理、社会与公共政策

Profiles · `business-management`, `political-science`, `political-economy`, `geoeconomics`

- Define whether the claim concerns people, teams, firms, institutions or states.
  Search adjacent terms. For survey/SEM work check respondent knowledge, level,
  temporal ordering, common-source bias and competing measurements. Population
  estimates need a frame, sampling basis, strata, clusters, weights and nonresponse.
- For conjoint experiments record randomized attributes, prohibited combinations,
  repeated tasks and the target contrast. In text or network analysis validate
  entity resolution, boundaries, timing and the interpretation of topics or ties.
- For cases and process tracing test rival mechanisms against dated events,
  actors' accounts and source access. Separate testimony from inference.
  For policy and sanctions trace enactment, implementation, enforcement,
  exposure, response and outcome. Check concurrent reforms and spillovers.
- Explain how access and researcher position shape qualitative evidence.
  Protect employees, interviewees and politically exposed participants against
  deductive identification. Organization permission alone cannot establish
  voluntary participation. Bound transfer to the observed institutional setting.

[APA JARS](https://www.apa.org/pubs/journals/resources/apa-style-jars.html) · [quality guidance](https://www.thematicanalysis.net/quality-in-ta/)

## Education and psychology · 教育、心理与量表

Profiles · `education`, `psychology`

- Match construct, age, grade, instrument edition, language and setting.
  Search instrument versions and relevant ERIC or PsycINFO terminology.
  For EFA/CFA/IRT examine item provenance, response process, model uncertainty
  and validation samples. Alpha or fit cutoffs alone cannot establish validity.
  Check invariance or DIF before group, language or time comparisons.
- Separate school or classroom assignment from pupil observations. Low ICC
  does not remove clustering. Check baseline, contamination, fidelity,
  attrition, repeated measures and missing follow-up. Respect replicate weights
  and plausible values in large assessments.
- For learning analytics split by student, cohort or time and check calibration
  and subgroup performance. A cross-sectional indirect path cannot establish
  mediation. Specify timing, alternative mechanisms and interaction scale.
- For mixed methods explain priority, sequence, sample linkage and integration.
  Compare convergent and conflicting results in a joint display. Reflexive
  thematic analysis need not require inter-rater reliability or saturation.
  Check power relationships, assent, instrument permissions and small-group privacy.

[APA JARS](https://www.apa.org/pubs/journals/resources/apa-style-jars.html) · [WWC standards briefs](https://ies.ed.gov/ncee/wwc/standardsbriefs) · [IEA tools](https://www.iea.nl/data-tools/tools) · [Braun and Clarke's FAQ](https://www.thematicanalysis.net/faqs/)

## Health and biomedical research · 医药与公共卫生

Profiles · `biomedical`, `epidemiology`

- Link trial registry, protocol and reports. Preserve outcome definitions,
  denominators, time horizons and effect scales. Distinguish odds from risks
  and relative from absolute changes. Keep recommendations within study scope.
- For trials check allocation concealment, masking, estimand, analysis
  population and intercurrent events. For observational data align eligibility,
  time zero and exposure. Examine outcome validation, confounding, selection
  and missingness. Document actual secondary-use permission and restrictions.
- For diagnostic accuracy specify intended role, index and reference tests,
  thresholds, verification, blinding and participant flow. For prediction
  check feature availability at use time, calibration, discrimination,
  independent validation and applicability to the target setting.
- Separate biological and technical replicates, batch effects and multiplicity
  in laboratory or omics reports. For service or economic evaluations specify
  perspective, comparator, implementation, costs, outcomes and time horizon.
  Check repeated cohorts and shared controls before synthesis. Use G1/G2 for
  the reporting standard appropriate to the design and study stage.

[EQUATOR's study-type library](https://www.equator-network.org/library/) · [CONSORT/SPIRIT statements](https://www.consort-spirit.org/published-statements) · [PRISMA 2020](https://www.prisma-statement.org/prisma-2020) · [Cochrane Handbook, Chapter 10](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10)

## Computing and engineering · 计算机、人工智能与工程

Profile · `cs-ai`

- Distinguish proof, simulation, measured performance and user experience.
  Record paper, dataset, code, benchmark and model versions separately.
  For theory give definitions, assumptions, derivation, complexity and edge cases.
- Bind each metric to the evaluation unit, split, variant, tuning budget and
  uncertainty source. Split before fitting preprocessing. Separate development,
  tuning and independent testing. Justify baselines and component ablations.
- For generative systems record prompts, decoding, retrieval, tools, test
  provenance, contamination risks and scoring. Check automated labels against
  authorized reference material. Review licenses, privacy and subgroup errors.
  For HCI record accessibility, task order, learning and selection effects.
- For systems report hardware, software, workload, warmup, measurement window,
  repeats and latency or throughput distributions. For hardware check sampling
  rate, calibration, synchronization, operating conditions and uncertainty.
  For simulation verify equations, units, initial and boundary conditions,
  solver tolerances, convergence and independent validation.

[NeurIPS checklist](https://neurips.cc/public/guides/PaperChecklist) · [NIST measurement-process guidance](https://www.nist.gov/publications/nistsematech-engineering-statistics-handbook-chapter-2-measurement-process)

## Environment and spatial research · 生态、环境与地理

Profile · `ecology-environmental`

- Search taxonomic synonyms, local names, habitats and process scales.
  Bind each site and date to product version, spatial support, coordinate
  reference system, sensor, resolution and temporal alignment.
- Separate randomized plots, blocks, repeated visits and independent sites.
  For occurrence data retain effort, detection probability and the definition
  of background or absence. Distinguish nondetection, below detection limit,
  missingness and structural zero.
- Check spatial weights, boundaries, dependence, seasonality and exposure
  windows. Justify spatial or temporal holdouts by process scale. For remote
  sensing check reference labels, cloud masking and leakage across tiles.
- Show map coverage and uncertainty. Separate observed change, attribution
  and scenario projections. Validate simulations apart from calibration.
  For policy effects check comparators, concurrent events and spillovers.
  Respect permits, community knowledge and sensitive-species locations.

[NIST measurement-process guide](https://www.nist.gov/publications/nistsematech-engineering-statistics-handbook-chapter-2-measurement-process)

## Humanities, language and law · 人文、语言与法学

Choose an existing method profile only when it fits the question.

- Bound corpus, period, language, genre and jurisdiction. Search historical
  terminology, variant spellings, languages and catalog identifiers. Separate
  originals, editions, translations and commentary. Record provenance, purpose,
  chronology and page, folio, line or archive locator. Silence in a collection
  alone cannot establish absence.
- For close reading show the linguistic evidence, interpretive lens and
  rival readings. For corpus work document sampling, annotation, tokenization,
  validation and units. In experiments account for participants, stimuli,
  proficiency, order effects and dependence across people and items.
- For conceptual work test premises and inference steps against objections
  and counterexamples. For law retain the court or issuer, hierarchy, status,
  effective date, pinpoint and holding. Check later treatment. Separate
  authority from commentary, proposals and observed social effects.
- Preserve original-language quotations and identify translations. Respect
  archive terms, quotation and image rights, community restrictions and
  oral-history consent. Organize sections around the argument and sources.

[Library of Congress primary-source tools](https://www.loc.gov/programs/teachers/getting-started-with-primary-sources/guides/)
