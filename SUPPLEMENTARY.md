# Supplementary material: reader's guide

*Which Deployment Risk Endpoints Survive Stratified Missingness Counts?*

The [mathematical supplement](supplement.md) contains the tail-bin special case (Appendix A), the derivations and counterexample (B), and the supporting data tables (C). Appendix D of the paper describes the reproduction boundary. This guide maps the paper to the executable artifact. Run commands from the repository root.

| Paper location | What to inspect | Evidence and interpretation |
|---|---|---|
| §3, Theorem 1; Appendix B.1–B.2 | `supplement.md` | For a given histogram, all mass strictly below the dual threshold, $H_l(z)$, must be selected; the tied mass, $B_l(z)$, is available for partial allocation. Within one endpoint, **one histogram** must satisfy all row counts. Upper and lower endpoints may use different witnesses. |
| §4, Theorem 2; Appendix B.3 | `theory/audit.py`, `theory/check_witness.py` | Feasible allocations establish preservation. A contradictory capacity or a violated cut excludes the old endpoint; it does not give the new value. |
| §5, Table 2; Appendix B.4 | `theory/check_coordinate_projection.py` | Each of the four coordinates is attainable separately. The joint request requires 40 units across a cut that allows only 38. The separate attainment calculation in B.4 gives the refined lower bound. |
| §6.1, Table 3 | `python -B theory/audit.py --detail` | A fresh solver run over 76 legal tables on six constructed models. The archived study reports 152 endpoint decisions, not 152 deployments. |
| §6.2, Figure 3(a); Table C2 | `data/prespecified.json`, `figure3/A_masks.csv` | Thirty prespecified masks on the VizWiz cohort yield 14 distinct count tables and 60 preserved endpoint decisions. A mask is not a distinct count table. |
| §6.2, Figure 3(b,c), Table 4; Table C3 | `data/counterfactual.json`, `data/tail_bounds.json`, `figure3/B_legal_tables.csv` | With 102 missing images, the low-brightness count ranges from 0 to 102. Exact tail-capacity comparisons classify all 103 legal tables. The separate counterfactual LP evaluated only the three boundary tables, at 0, 1 and 2. C3's refined values come from that LP, not from cut deficits. |
| §6.3, Table 5; Table C1 | `data/timing.json`, `tables.py`, `benchmark/` | Table 5 uses the 16-query subset of C1. C1 retains both batch sizes and both seeds. The ratio is the median of paired ratios, not a ratio of reported medians. A new time measurement need not equal the archived one. |

**Fast path.** Run `python -B verify_artifact.py` to check the distributed files, regenerate C1–C3 in memory, and reconcile Figure 3 with the released aggregate records. This path uses no optimizer, GPU, external dataset, or network. The hash check verifies consistency with the included manifest; it is not an external signature.

**Algorithm path.** The [README](README.md) gives the CPU environment, commands for the three-way comparison and counterexample, and an optional timed benchmark. `replay_counts.py` checks the 30 mask records and three counterfactual boundary tables; it does not run 103 counterfactual LPs.

**Scope.** The package starts at calibrated histograms and counts. It does not distribute raw VizWiz examples, per-example losses, predictor training, or the inputs needed to recompute the predictor's bootstrap interval. Appendix A's earlier 486-cell timing study is background, not a rerun target of this release. Figures 1 and 2 are explanatory diagrams; the Figure 3 folder reproduces the experimental decisions and panel counts, not a guarantee of pixel-identical artwork.
