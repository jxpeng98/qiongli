---
id: proposal-writer
stage: F_writing
description: "Compatibility name for manuscript-architect. Proposal Writer."
inputs:
  - type: RQSet
  - type: GapAnalysis
  - type: TheoreticalFramework
  - type: ContributionStatement
  - type: DesignSpec
  - type: AnalysisPlan
  - type: DataManagementPlan
  - type: VenueAnalysis
    required: false
outputs:
  - type: ResearchProposal
    artifact: "proposal/research_proposal.md"
tools: [filesystem]
tags: [writing, proposal, opening-report, prospectus, study-plan, drafting]
domain_aware: true
---

# Proposal Writer

## Purpose

Use `skills/F_writing/manuscript-architect.md` for this request.

## Process

Use `references/methods/proposal.md` for a research proposal or opening report (开题报告). It is not a preregistration.
Preserve the requested scope and formal task outputs.
