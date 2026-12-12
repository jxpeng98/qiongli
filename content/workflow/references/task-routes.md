# Task routes

Use the workflow in `workflows/`. Outputs are relative to `RESEARCH/[topic]/` for formal runs. For `paper` rows, use the listed skills directly.

| ID | Workflow | Required skills | Outputs |
|---|---|---|---|
| A1 | /paper | question-refiner, metadata-enricher, self-critique | framing/research_question.md |
| A1_5 | /paper | hypothesis-generator, question-refiner, self-critique | framing/hypothesis.md |
| A2 | /paper | contribution-crafter, question-refiner, manuscript-architect | framing/contribution_statement.md |
| A3 | /build-framework | theory-mapper, question-refiner | theoretical_framework.md |
| A4 | /find-gap | gap-analyzer, academic-searcher | gap_analysis.md |
| A5 | /paper | venue-analyzer, academic-searcher, academic-context-maintainer | framing/venue_analysis.md |
| B1 | /lit-review | academic-searcher, paper-screener, model-collaborator, fulltext-fetcher, paper-extractor, quality-assessor, prisma-checker, evidence-synthesizer, self-critique | protocol.md, search_strategy.md, search_log.md, search_results.csv, dedup_log.csv, snowball_log.md, screening/, notes/, bibliography.bib, retrieval_manifest.csv, extraction_table.md, quality_table.md, synthesis_matrix.md, synthesis.md |
| B1_5 | /lit-review | concept-extractor, question-refiner | literature/concept_extraction.md |
| B2 | /paper-read | paper-extractor, fulltext-fetcher, metadata-enricher, citation-formatter | notes/, bibliography.bib, retrieval_manifest.csv, literature/paper_reading_summary.md, literature/paper_reading_matrix.md |
| B3 | /lit-review | citation-snowballer, metadata-enricher | snowball_log.md, search_results.csv, dedup_log.csv |
| B4 | /academic-write | manuscript-architect, citation-formatter | manuscript/manuscript.md |
| B5 | /lit-review | citation-formatter, reference-manager-bridge | bibliography.bib, references.ris, references.json |
| B6 | /lit-review | literature-mapper, paper-extractor, academic-context-maintainer | literature/literature_map.md |
| C1 | /study-design | study-designer, question-refiner, self-critique | study_design.md, design/method-diagnostic-report.md, design/validity-threat-matrix.md |
| C1_5 | /study-design | rival-hypothesis-designer, study-designer | design/rival_hypotheses.md |
| C2 | /study-design | study-designer, ethics-irb-helper | instruments/ |
| C3 | /study-design | study-designer, variable-constructor, code-builder | analysis_plan.md, design/variable_spec.md |
| C3_5 | /study-design | robustness-planner, study-designer | design/robustness_plan.md, design/method-diagnostic-report.md, design/validity-threat-matrix.md |
| C4 | /study-design | study-designer, dataset-finder, variable-constructor, ethics-irb-helper | data_management_plan.md, design/dataset_plan.md |
| C5 | /study-design | study-designer, metadata-enricher, academic-context-maintainer | preregistration.md |
| D1 | /ethics-check | ethics-irb-helper, study-designer, self-critique | ethics_irb.md |
| D2 | /academic-write | statement-generator, manuscript-architect | manuscript/manuscript.md |
| D3 | /ethics-check | deidentification-planner, ethics-irb-helper, academic-context-maintainer | compliance/deidentification_plan.md |
| E1 | /synthesize | evidence-synthesizer, quality-assessor | meta_analysis_plan.md |
| E2 | /synthesize | effect-size-calculator, evidence-synthesizer, paper-extractor | effect_size_table.md |
| E3 | /synthesize | evidence-synthesizer, code-builder, model-collaborator, self-critique | meta_analysis_results.md |
| E3_5 | /synthesize | publication-bias-checker, stats-engine | synthesis/publication_bias.md |
| E4 | /synthesize | quality-assessor, evidence-synthesizer | grade_sof.md |
| E5 | /synthesize | evidence-synthesizer, manuscript-architect, qualitative-coding, academic-context-maintainer | synthesis.md, synthesis/qualitative_data_dictionary.md, synthesis/thematic_codebook.md |
| F1 | /paper-write | manuscript-architect, metadata-enricher | manuscript/outline.md |
| F2 | /academic-write | manuscript-architect, citation-formatter | manuscript/manuscript.md |
| F3 | /paper-write | manuscript-architect, analysis-interpreter, effect-size-interpreter, discussion-writer, citation-formatter, reporting-checker, self-critique | manuscript/manuscript.md, manuscript/discussion.md, manuscript/discussion_story_spine.md, manuscript/results_interpretation.md, manuscript/effect_interpretation.md |
| F4 | /paper-write | manuscript-architect, quality-assessor | manuscript/claims_evidence_map.md, evidence/claim-evidence-ledger.csv |
| F5 | /paper-write | manuscript-architect, table-generator, figure-specifier, metadata-enricher | manuscript/figures_tables_plan.md, manuscript/tables/, manuscript/figures/ |
| F6 | /paper-write | meta-optimizer, manuscript-architect, academic-context-maintainer | manuscript/meta_optimization.md |
| G1 | /compliance-check | reporting-checker, quality-assessor, self-critique | reporting_checklist.md |
| G2 | /compliance-check | prisma-checker, reporting-checker | prisma_checklist.md |
| G3 | /compliance-check | manuscript-architect, quality-assessor | manuscript/claims_evidence_map.md |
| G4 | /compliance-check | tone-normalizer, manuscript-architect, self-critique | compliance/tone_normalization.md |
| H1 | /submission-prep | submission-packager, reporting-checker, citation-formatter, self-critique | submission/cover_letter.md, submission/submission_checklist.md, submission/title_page.md, submission/highlights.md, submission/suggested_reviewers.md, submission/author_contributions_credit.md, submission/funding_statement.md, submission/coi_statement.md, submission/data_availability.md, submission/ai_disclosure.md, submission/supplementary_inventory.md |
| H2 | /rebuttal | rebuttal-assistant, manuscript-architect | revision/ |
| H2_5 | /rebuttal | reviewer-empathy-checker, self-critique | revision/reviewer_empathy_check.md |
| I1 | /code-build | code-builder, model-collaborator, self-critique | analysis/ |
| I2 | /code-build | code-builder, stats-engine, model-collaborator, metadata-enricher | analysis/ |
| I3 | /code-build | code-builder, data-cleaning-planner, data-merge-planner, model-collaborator, metadata-enricher | analysis/, data/cleaning_plan.md, data/merge_plan.md |
| I4 | /code-build | reproducibility-auditor, model-collaborator, self-critique | code/reproducibility_audit.md |
| H3 | /rebuttal | peer-review-simulation, model-collaborator, manuscript-architect, quality-assessor | revision/peer_review_simulation.md |
| H4 | /rebuttal | fatal-flaw-detector, limitation-auditor, self-critique, academic-context-maintainer | revision/fatal_flaw_analysis.md, revision/limitations_audit.md, revision/limitation_mitigations.md |
| H5 | /paper | journal-fit-recommender, venue-analyzer, manuscript-architect, quality-assessor, fatal-flaw-detector, academic-context-maintainer | submission/journal_fit_recommendation.md, submission/journal_fit_recommendation.json |
| I5 | /code-build | code-specification, self-critique | code/code_specification.md |
| I6 | /code-build | code-planning, model-collaborator | code/plan.md |
| I7 | /code-build | code-execution, model-collaborator | code/performance_profile.md, code/container_config/, code/documentation/, analysis/ |
| I8 | /code-build | code-review, model-collaborator | code/code_review.md |
| J1 | /proofread | ai-fingerprint-scanner, manuscript-architect | proofread/ai_detection_report.md |
| J2 | /proofread | human-voice-rewriter, ai-fingerprint-scanner | proofread/humanized_manuscript.md |
| J3 | /proofread | similarity-checker, human-voice-rewriter | proofread/similarity_report.md, proofread/citation-risk-report.md |
| J4 | /proofread | final-proofreader, similarity-checker | proofread/proofread_checklist.md |
| I9 | /code-build | release-packager, reproducibility-auditor | release/ |
| K1 | /academic-present | presentation-planner, manuscript-architect | presentation/presentation_plan.md |
| K2 | /academic-present | slide-architect, presentation-planner | presentation/slide_deck_spec.md |
| K3 | /academic-present | slidev-scholarly-builder, slide-architect, citation-formatter | presentation/slidev/, presentation/slides.bib |
| K4 | /academic-present | beamer-builder, slide-architect, citation-formatter | presentation/beamer/, presentation/slides.bib |
| L1 | /coursework | assignment-brief-analyzer, academic-context-maintainer | assignment/brief.md |
| L2 | /coursework | rubric-mapper, assignment-brief-analyzer | assignment/rubric_map.md, assignment/learning_outcomes.md |
| L3 | /coursework | coursework-architect, rubric-mapper | coursework/outline.md |
| L4 | /coursework | coursework-architect, citation-formatter | coursework/claim_evidence_plan.md, coursework/citation_plan.md |
| L5 | /coursework | coursework-architect, manuscript-architect | coursework/draft.md |
| L6 | /coursework | coursework-reviser, rubric-mapper | coursework/revision_plan.md |
| L7 | /coursework | coursework-reviser, academic-context-maintainer | assignment/submission_checklist.md |
| M1 | /dissertation | dissertation-planner, academic-context-maintainer | dissertation/dissertation_plan.md |
| M2 | /dissertation | chapter-architect, dissertation-planner | dissertation/chapter_map.md |
| M3 | /dissertation | chapter-architect, manuscript-architect | dissertation/chapters/ |
| M4 | /dissertation | supervisor-feedback-integrator, chapter-architect | dissertation/supervisor_feedback_log.md, dissertation/revision_plan.md |
| M5 | /dissertation | dissertation-planner, academic-context-maintainer | dissertation/milestone_plan.md |
| M6 | /dissertation | dissertation-readiness-checker, chapter-architect | dissertation/final_readiness.md |
| M7 | /dissertation | dissertation-readiness-checker, presentation-planner | dissertation/defense_prep.md |
