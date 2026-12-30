# Task routes

Use the workflow in `workflows/`. Outputs are relative to `RESEARCH/[topic]/` for formal runs. For `paper` rows, use the listed skills directly.

| ID | Workflow | Required scenarios | Outputs |
|---|---|---|---|
| A1 | /paper | question-refiner, citation-formatter, self-critique | framing/research_question.md |
| A1_5 | /paper | question-refiner, self-critique | framing/hypothesis.md |
| A2 | /paper | question-refiner, manuscript-architect | framing/contribution_statement.md |
| A3 | /build-framework | question-refiner | theoretical_framework.md |
| A4 | /find-gap | question-refiner, academic-searcher | gap_analysis.md |
| A5 | /paper | submission-packager, academic-searcher, academic-context-maintainer | framing/venue_analysis.md |
| B1 | /lit-review | academic-searcher, model-collaborator, paper-extractor, evidence-synthesizer, reporting-checker, self-critique | protocol.md, search_strategy.md, search_log.md, search_results.csv, dedup_log.csv, snowball_log.md, screening/, notes/, bibliography.bib, retrieval_manifest.csv, extraction_table.md, quality_table.md, synthesis_matrix.md, synthesis.md |
| B1_5 | /lit-review | academic-searcher, question-refiner | literature/concept_extraction.md |
| B2 | /paper-read | paper-extractor, citation-formatter | notes/, bibliography.bib, retrieval_manifest.csv, literature/paper_reading_summary.md, literature/paper_reading_matrix.md |
| B3 | /lit-review | academic-searcher, citation-formatter | snowball_log.md, search_results.csv, dedup_log.csv |
| B4 | /academic-write | manuscript-architect, citation-formatter | manuscript/manuscript.md |
| B5 | /lit-review | citation-formatter | bibliography.bib, references.ris, references.json |
| B6 | /lit-review | paper-extractor, academic-context-maintainer | literature/literature_map.md |
| C1 | /study-design | study-designer, question-refiner, self-critique | study_design.md, design/method-diagnostic-report.md, design/validity-threat-matrix.md |
| C1_5 | /study-design | study-designer | design/rival_hypotheses.md |
| C2 | /study-design | study-designer, ethics-irb-helper | instruments/ |
| C3 | /study-design | study-designer, code-builder | analysis_plan.md, design/variable_spec.md |
| C3_5 | /study-design | study-designer | design/robustness_plan.md, design/method-diagnostic-report.md, design/validity-threat-matrix.md |
| C4 | /study-design | study-designer, ethics-irb-helper | data_management_plan.md, design/dataset_plan.md |
| C5 | /study-design | study-designer, citation-formatter, academic-context-maintainer | preregistration.md |
| D1 | /ethics-check | ethics-irb-helper, study-designer, self-critique | ethics_irb.md |
| D2 | /academic-write | ethics-irb-helper, manuscript-architect | manuscript/manuscript.md |
| D3 | /ethics-check | ethics-irb-helper, academic-context-maintainer | compliance/deidentification_plan.md |
| E1 | /synthesize | evidence-synthesizer | meta_analysis_plan.md |
| E2 | /synthesize | evidence-synthesizer, paper-extractor | effect_size_table.md |
| E3 | /synthesize | evidence-synthesizer, code-builder, model-collaborator, self-critique | meta_analysis_results.md |
| E3_5 | /synthesize | evidence-synthesizer, code-builder | synthesis/publication_bias.md |
| E4 | /synthesize | evidence-synthesizer | grade_sof.md |
| E5 | /synthesize | evidence-synthesizer, manuscript-architect, academic-context-maintainer | synthesis.md, synthesis/qualitative_data_dictionary.md, synthesis/thematic_codebook.md |
| F1 | /paper-write | manuscript-architect, citation-formatter | manuscript/outline.md |
| F2 | /academic-write | manuscript-architect, citation-formatter | manuscript/manuscript.md |
| F3 | /paper-write | manuscript-architect, citation-formatter, reporting-checker, self-critique | manuscript/manuscript.md, manuscript/discussion.md, manuscript/discussion_story_spine.md, manuscript/results_interpretation.md, manuscript/effect_interpretation.md |
| F4 | /paper-write | manuscript-architect, evidence-synthesizer | manuscript/claims_evidence_map.md, evidence/claim-evidence-ledger.csv |
| F5 | /paper-write | manuscript-architect, citation-formatter | manuscript/figures_tables_plan.md, manuscript/tables/, manuscript/figures/ |
| F6 | /paper-write | manuscript-architect, academic-context-maintainer | manuscript/meta_optimization.md |
| G1 | /compliance-check | reporting-checker, evidence-synthesizer, self-critique | reporting_checklist.md |
| G2 | /compliance-check | reporting-checker | prisma_checklist.md |
| G3 | /compliance-check | manuscript-architect, evidence-synthesizer | manuscript/claims_evidence_map.md |
| G4 | /compliance-check | final-proofreader, manuscript-architect, self-critique | compliance/tone_normalization.md |
| H1 | /submission-prep | submission-packager, reporting-checker, citation-formatter, self-critique | submission/cover_letter.md, submission/submission_checklist.md, submission/title_page.md, submission/highlights.md, submission/suggested_reviewers.md, submission/author_contributions_credit.md, submission/funding_statement.md, submission/coi_statement.md, submission/data_availability.md, submission/ai_disclosure.md, submission/supplementary_inventory.md |
| H2 | /rebuttal | peer-review-simulation, manuscript-architect | revision/ |
| H2_5 | /rebuttal | peer-review-simulation, self-critique | revision/reviewer_empathy_check.md |
| I1 | /code-build | code-builder, model-collaborator, self-critique | analysis/ |
| I2 | /code-build | code-builder, model-collaborator, citation-formatter | analysis/ |
| I3 | /code-build | code-builder, model-collaborator, citation-formatter | analysis/, data/cleaning_plan.md, data/merge_plan.md |
| I4 | /code-build | reproducibility-auditor, model-collaborator, self-critique | code/reproducibility_audit.md |
| H3 | /rebuttal | peer-review-simulation, model-collaborator, manuscript-architect, evidence-synthesizer | revision/peer_review_simulation.md |
| H4 | /rebuttal | peer-review-simulation, self-critique, academic-context-maintainer | revision/fatal_flaw_analysis.md, revision/limitations_audit.md, revision/limitation_mitigations.md |
| H5 | /paper | submission-packager, manuscript-architect, evidence-synthesizer, peer-review-simulation, academic-context-maintainer | submission/journal_fit_recommendation.md, submission/journal_fit_recommendation.json |
| I5 | /code-build | code-builder, self-critique | code/code_specification.md |
| I6 | /code-build | code-builder, model-collaborator | code/plan.md |
| I7 | /code-build | code-builder, model-collaborator | code/performance_profile.md, code/container_config/, code/documentation/, analysis/ |
| I8 | /code-build | reproducibility-auditor, model-collaborator | code/code_review.md |
| J1 | /proofread | final-proofreader, manuscript-architect | proofread/ai_detection_report.md |
| J2 | /proofread | final-proofreader | proofread/humanized_manuscript.md |
| J3 | /proofread | final-proofreader | proofread/similarity_report.md, proofread/citation-risk-report.md |
| J4 | /proofread | final-proofreader | proofread/proofread_checklist.md |
| I9 | /code-build | reproducibility-auditor | release/ |
| K1 | /academic-present | presentation-planner, manuscript-architect | presentation/presentation_plan.md |
| K2 | /academic-present | presentation-planner | presentation/slide_deck_spec.md |
| K3 | /academic-present | presentation-planner, citation-formatter | presentation/slidev/, presentation/slides.bib |
| K4 | /academic-present | presentation-planner, citation-formatter | presentation/beamer/, presentation/slides.bib |
| L1 | /coursework | coursework-architect, academic-context-maintainer | assignment/brief.md |
| L2 | /coursework | coursework-architect | assignment/rubric_map.md, assignment/learning_outcomes.md |
| L3 | /coursework | coursework-architect | coursework/outline.md |
| L4 | /coursework | coursework-architect, citation-formatter | coursework/claim_evidence_plan.md, coursework/citation_plan.md |
| L5 | /coursework | coursework-architect, manuscript-architect | coursework/draft.md |
| L6 | /coursework | coursework-architect | coursework/revision_plan.md |
| L7 | /coursework | coursework-architect, academic-context-maintainer | assignment/submission_checklist.md |
| M1 | /dissertation | dissertation-planner, academic-context-maintainer | dissertation/dissertation_plan.md |
| M2 | /dissertation | dissertation-planner | dissertation/chapter_map.md |
| M3 | /dissertation | dissertation-planner, manuscript-architect | dissertation/chapters/ |
| M4 | /dissertation | dissertation-planner | dissertation/supervisor_feedback_log.md, dissertation/revision_plan.md |
| M5 | /dissertation | dissertation-planner, academic-context-maintainer | dissertation/milestone_plan.md |
| M6 | /dissertation | dissertation-planner | dissertation/final_readiness.md |
| M7 | /dissertation | dissertation-planner, presentation-planner | dissertation/defense_prep.md |
