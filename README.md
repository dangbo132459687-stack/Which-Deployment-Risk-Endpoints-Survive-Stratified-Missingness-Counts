# Endpoint preservation under stratified missingness counts

Research artifact for *Which Deployment Risk Endpoints Survive Stratified Missingness Counts?* The input is a fixed calibration histogram with local and population CDF bands, a total missing count, and a new table by stratum. The output is one preservation decision per endpoint, with witnesses or infeasibility certificates. A negative certificate does not compute the updated endpoint.

## Start here: reproduce the printed numbers

From the root of this directory, using Python 3.9 or later and **no third-party packages**:

```sh
python -B verify_artifact.py
python tables.py C1
python tables.py C2
python tables.py C3
```

The first command verifies file hashes, the three CSV tables and the Figure 3 counts. Expect a single `OK:` line. For the mapping from each theorem, figure and table to the released evidence, see the [supplementary material guide](SUPPLEMENTARY.md).

To render Figure 3 from its included CSVs, use a separate plotting environment with Matplotlib (3.5 or later) and run `python figure3/plot_figure3.py --out-dir outputs/figure3`. No scientific solver is needed. The PDF and PNG show the archived decisions; the other 100 legal configurations are analytic classifications, not extra counterfactual LP runs.

The three `tables.py` commands read the released observations and print CSV to standard output, without downloading data or starting any experiment. C1 reconstructs the 12 paired timing rows from 320 measured method repeats, matching methods by fixture, stream, batch size and repeat. A ratio above one favors the network. C2 groups 30 prespecified masks into 14 tables. C3 reports three deliberately chosen counterfactual tables, not three additional observed masks. The same outputs are available in `tables/`. Greater numeric precision than in the manuscript is intentional. See [supplemental proofs and tables](supplement.md).

## Algorithm and independent verifier

For the scientific entries below, use a dedicated Linux CPU environment. For comparability the laboratory used CPython 3.9.25, NumPy 1.19.5 and SciPy 1.9.3; native HiGHS 1.7.2 is required only for the timing comparison. Do not use `python -O` or `PYTHONOPTIMIZE`: arithmetic checks use assertions.

```sh
python -m pip install -r requirements-science.txt
python -B theory/audit.py --detail
python -B theory/check_coordinate_projection.py
python -B replay_counts.py
```

- `theory/audit.py`: original CM/CJ LP, threshold-prefix LP and exact circulation for all 76 count tables on six fixtures. Expected aggregate: 152 endpoint decisions; 100 attaining witnesses, 45 direct bound conflicts and 7 nontrivial cuts. `--detail` prints each input table and both original and refined endpoint values. `theory/check_witness.py` verifies evidence without importing an optimizer.
- `theory/check_coordinate_projection.py`: the four distinct coordinate witnesses and the jointly infeasible table in Section 5. Expected cut: required incoming flow 40, allowed outgoing flow 38. This is separate from the 76-table audit.
- `replay_counts.py`: reconstructs the calibrated instance from the released two source histograms, source total histogram, target stratum sizes and missing count. Recomputes decisions and checks generated evidence through the field adapter used in the study. It compares decisions with archived results on the 30 masks and three counterfactual tables. It does not train the predictor or measure predictive utility. Numeric CJ values in C3 come from the archived reference LP.

## Optional: rerun the warm-start CPU study

This is an experiment, not necessary for recalculating Table C1. On Linux x86-64, in the Python 3.9 environment above, install the matching native binding into a temporary dependency directory. The declared NumPy version must be kept; do not let the binding upgrade it. Use an idle CPU permitted by your scheduler.

```sh
deps=$(mktemp -d)
python -m pip install --only-binary=:all: --no-deps --target "$deps" highspy==1.7.2
cpu=$(python -c 'import os; print(min(os.sched_getaffinity(0)))')
out=$(mktemp -d)
PAPER_B_NATIVE_DEPS="$deps" taskset -c "$cpu" python -B benchmark/evaluate.py "$out/metrics.json"
echo "$out/metrics.json"
```

The frozen evaluator runs 48 diagnostic basis traces before paired timing, then two seeds, batch sizes 1/16, one warm-up and five measured repeats. Look for `protocol_completed=1` and 320 timing rows. The original job used single-threaded native HiGHS throughout and charged CM preprocessing, query solving, evidence generation and verification. Different machines will have different timings. See `benchmark/data.json` for the fixed grid. The mathematical fixtures permit continuous mass even when table counts are integral.

## Data boundary and provenance

`data/` contains aggregate count tables, calibration summaries, archived endpoint decisions and selected timing fields only. The package does not include original VizWiz images, question text, target labels, masks at the individual-example level, embeddings, model weights, individual losses, server logs or session history. It starts **after** feature extraction and calibration; it does not reproduce the predictor-training pipeline, bootstrap intervals or the separate legacy 486-cell screening benchmark. No network access is required after installing scientific dependencies. `SOURCE.json` records the input measurement hashes and retained fields; `SHA256SUMS` records the bytes of the distributed files. On Linux run `sha256sum -c SHA256SUMS` from the root. Aggregate counts are not samples of natural deployment frequencies.
