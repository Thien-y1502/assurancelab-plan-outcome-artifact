# Release and Provenance Summary — Plan-to-Outcome Verification

Status: frozen empirical evaluation results; all tables and figures are deterministically generated from recorded recovery benchmark fixtures without modifying benchmark runs, seeds, splits, or oracles.

## Principal Recorded Quantities

| Quantity | Value | Scope and Interpretation |
|---|---:|---|
| P4 Docker paired rows | 360 | 6 fault scenarios x 30 replicates x 2 paired arms |
| Skipped-arm document-only positive | 180 | 180 of 180 skipped cases; unsupported positives on binary oracle |
| Skipped-arm action-aware positive | 0 | 180 indeterminate decisions; zero observed joint false assurance |
| Categorical accuracy (both P4 Docker methods) | 0.500 | Exact state comparison against binary oracle |
| P4 synthetic action-aware mean accuracy | 0.9667 | Summarized across 5 seeds (120 rows/seed); executed branch oracle-informed |
| P5 Docker stored decisions | 31 Positive / 49 Indeterminate | Raw stored decision state; 31/80 (0.3875) exact accuracy |
| P5 Docker re-evaluated decisions | 31 Positive / 37 Negative / 12 Indeterminate | Evaluated contract rule; 68/80 (0.8500) exact accuracy |
| P5 state-to-negative difference | 37 | Same 80 records under two distinct decision semantics |
| P5 origin topology digests | 4 | One topology digest per archetype |
| Compiled IEEE manuscript pages | 20 | `IEEEtran_1` conference mode preserved verbatim |

## Figure and Artifact Manifest
- Six publication-grade figures (`fig1`–`fig6`) stored under `figures_studio/` with Type-42 PDF, live-text SVG, 600 DPI PNG, CSV data sources, and SHA-256 `provenance.json`.
- Zero proprietary engine source code or private environment identifiers are included in the public repository.
