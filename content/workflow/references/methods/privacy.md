# De-identification and residual disclosure risk

Use D3 in `references/stage-D-ethics.md`. Start with the permitted uses and intended recipients. No method alone establishes authorization or guarantees anonymity.

1. Inventory direct identifiers and combinations such as dates, location, occupation and rare events. Include free text, filenames, metadata, voice, faces and linkage with outside datasets.
2. For each field record purpose, retention need, transformation, responsible person and residual risk. Suppress unnecessary fields, separate keys and restrict access. Where linkage is needed, distinguish a coded identifier from anonymous data.
3. Compare feasible generalization, suppression, aggregation or restricted access. Recheck rare combinations and the effect on group sizes, inference and reproducibility. Document the chosen threat model. A group-size rule alone cannot address sensitive attribute disclosure.
4. For a proposed release, document recipient controls, review, permitted exports, key destruction and incident response. Verify the actual release artifact before claiming checks passed. If residual risk or permission is unresolved, keep release pending.

| Data element | Threat and possible linkage | Mitigation | Utility cost | Remaining risk | Verification |
|---|---|---|---|---|---|
