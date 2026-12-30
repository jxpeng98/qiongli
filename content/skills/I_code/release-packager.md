---
id: release-packager
stage: I_code
description: "Compatibility name for reproducibility-auditor. Release Packager."
inputs:
  - type: AnalysisCode
  - type: ReproducibilityReport
    required: false
outputs:
  - type: ReleasePackage
    artifact: "release/"
tools: [filesystem, code-runtime]
tags: [code, release, packaging, Zenodo, reproducibility, README]
domain_aware: false
---

# Release Packager

## Purpose

Use `skills/I_code/reproducibility-auditor.md` for this request.

## Process

Select only the relevant part of `references/methods/release.md`. I9 · Assemble a releasable subset with documented omissions and reuse terms.
Preserve the requested scope and formal task outputs.
