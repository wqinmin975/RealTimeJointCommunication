# Reproduction package — *Real-Time Joint Communication--Compute Scheduling for Split Foundation-Model Inference in UAV-Vehicular Aerial Networks*

This is the authoritative reproduction entry point for the manuscript submitted to **IEEE
Transactions on Vehicular Technology**. All numeric claims below are taken from the Phase B final
products regenerated 2026-12-15/16, which are byte-identical to the copies in `repro/supplement/`.
The top-level `README.md` is a short orientation page; if it conflicts with this file, this file wins.

## 1. Title

- Manuscript: *Real-Time Joint Communication--Compute Scheduling for Split Foundation-Model
  Inference in UAV-Vehicular Aerial Networks*, Ad Hoc Networks (not yet published).
- Authors: Wang Qinmin, Wang Zixin, Han Liang, Pei Fenggui, and Chen Chuxiang (corresponding).
  Canonical metadata: `CITATION.cff` (identical to `paper/CITATION.cff`).
- `AUTHOR TODO`: article DOI, Zenodo DOI, repository URL at deposit — no DOI is invented here.

## 2. Description

### Read this first — authoritative scope

- Only `sim_analysis_3gpp.py` and the helper scripts in §4 are the reported pipeline.
  `sim_analysis.py` and `hrl_airborne_fm_v1.py`...`v5.py` (and `opt_gap.py` / `opt_gap.csv`) are
  **HISTORICAL toy prototypes** on an idealised free-space channel — not the paper's pipeline.
- `validate_aerpaw.py --demo` is a **SYNTHETIC** self-check. Only `--csv-dir` runs against the
  real AERPAW data are the measured validation. Demo output is isolated to `*_demo.*` files marked
  `data_mode="synthetic-demo"`.
- Latency values are single-machine `time.perf_counter()` wall-clock measurements and **fluctuate
  run to run**; objective values J are deterministic.

The scheduler jointly selects transmit power, bandwidth, UAV 3-D position, model-split point,
quantisation bits and early-exit flags under latency, accuracy and feasibility constraints. The
reported method is accelerated SCA-BCD with DPP-compliant pre-built linearisations, closed-form
bandwidth/control updates and CLARABEL cone programs, on a 3GPP TR 38.901 aerial channel driven by a
trace-shaped demand proxy and a measured UWB mobility profile, validated against AERPAW A2G
path-loss measurements.

## 3. Dataset Information

### External measured data

- **AERPAW A2G path loss:** Dryad **10.5061/dryad.2ngf1vj4r**. The ~17 GB raw package is not
  redistributed; `f10.csv`...`f13.csv` are read through `validate_aerpaw.py --csv-dir`.
- **Mendeley CIR v2:** **10.17632/8p6r8ft4fz.2** (CC BY 4.0). Raw `.mat` files under `data_raw/`
  are gitignored and not redistributed; the derived input is `mendeley_cir_calibration_input.json`.
- **Azure LLM Inference Trace 2024:** CC BY 4.0, GitHub `Azure/AzurePublicDataset`, release
  `dataset-llm-2024`; cite DynamoLLM (HPCA 2025, arXiv:2408.00741). Derived proxy is
  `azure_trace_demand.json`.
- **Self-collected UWB `.pkl`:** external, not shipped; the derived `measured_tracks.json` ships and
  is the only mobility input the main simulation reads (`load_trace_demand` speed profile).

### Supplementary Data S1 (machine-readable, shipped)

`repro/supplement/` holds 13 CSV/JSON files (329,668 B = 0.3144 MiB), within the <=50 MB total /
<=30 MB per-file limits. Per-file sizes, hashes and roles are in `SUPPLEMENT_MANIFEST.md`; the
numeric-to-script map with caveats is in `provenance.md`. Excluded: PDF, fonts, images, `.tex`,
`.pyc`, `.zip`, `.md`, the 17 GB raw AERPAW CSV, historical `opt_gap.csv`, and `.py` source
(archived via repository + DOI, not duplicated here).

Size/type/JSON self-check (re-run after adding or removing files):

```bash
python - <<'PY'
import json, csv
from pathlib import Path
d = Path("repro/supplement"); files = sorted(p for p in d.iterdir() if p.is_file())
total = 0
for p in files:
    s = p.stat().st_size; total += s
    assert s <= 30 * 1024 * 1024, p.name
    assert p.suffix.lower() in {".csv", ".json"}, p.name
    if p.suffix == ".json":
        def bad(x): raise ValueError("non-finite JSON token: " + x)
        json.load(p.open(encoding="utf-8"), parse_constant=bad)
assert total <= 50 * 1024 * 1024
print("files", len(files), "bytes", total, "OK")
PY
```

This run: 13/13 files present, all JSON strict-parsed, size/type assertions pass.

### Synthetic / measured isolation

Real runs write `aerpaw_validation.json` / `.png`; `--demo` writes `aerpaw_validation_demo.*` and
refuses the real artifact names. Every JSON carries `data_mode` (`measured` / `synthetic-demo`) and
`is_real_measurement`; demo outputs also carry a `notice`. `aerpaw_validation.json` carries
`measurement_source_doi`, `rmse_nlos_db_note` and `provenance_note` (curation metadata; measurement
values unchanged). `rmse_nlos_db` is JSON `null` because `frac_model_los=1.0` makes the NLOS-subset
RMSE undefined.

### Hard-coded external paths -> `--csv-dir`

`validate_aerpaw.py`, `aerpaw_validation_detail.py` and `make_aerpaw_paper_fig.py` take the AERPAW
CSV directory via `--csv-dir` (old `E:/AERPAW/ds32/data` kept only as a documented default).

## 4. Code Information

### Authoritative scripts (script -> command -> output)

All commands run from the repository root `airborne_fm_sim/`.

| Script | Command | Produces |
|--------|---------|----------|
| `sim_analysis_3gpp.py` | `python sim_analysis_3gpp.py` | `ablation.csv`, `paper/figs/{ablation,convergence,mpc_evolution,v3_evolution,v4_evolution,v5_warmstart}.png` |
| `sim_analysis_3gpp.py` (multi-start) | `python sim_analysis_3gpp.py --multistart --seeds 0 1 2 3 4 --rounds 40` | `paper/data/convergence_multistart_{summary.json,traces.csv,summary.md}` |
| `channel_3gpp.py`, `channel_38901_fading.py` | imported by the above | channel / fading model; `PL_CALIB_OFFSET_DB=-1.7`, `ULA_LOS_DELAY_SPREAD_S=104e-9` |
| `opt_gap_3gpp.py` | `python opt_gap_3gpp.py` | `opt_gap_3gpp.csv`, `opt_gap_3gpp.json`, `paper/figs/opt_gap*.png` |
| `make_channel_fig.py` | `python make_channel_fig.py` | `channel_calib.json`, `paper/figs/channel_calib.png` |
| `make_fading_fig.py` | `python make_fading_fig.py` | `fading_calib.json`, `paper/figs/fading.png` |
| `calibrate_official_fading.py` | `python calibrate_official_fading.py` | `calib_official.json` |
| `validate_aerpaw.py` | `python validate_aerpaw.py --csv-dir <AERPAW_csv_dir>` | `aerpaw_validation.json`, `aerpaw_validation.png` |
| `aerpaw_validation_detail.py` | `python aerpaw_validation_detail.py --csv-dir <AERPAW_csv_dir>` | `aerpaw_validation_detail.json/.png` |
| `make_aerpaw_paper_fig.py` | `python make_aerpaw_paper_fig.py --csv-dir <AERPAW_csv_dir>` | `paper/figs/aerpaw_measured.png` |
| `azure_trace_demand_gen.py` | `python azure_trace_demand_gen.py` (network required) | `repro/supplement/azure_trace_demand.json` |
| `repro/parse_mendeley_cir.py` | `python repro/parse_mendeley_cir.py` (raw `data_raw/` required) | `repro/supplement/mendeley_cir_calibration_input.json` |

### Archival

`.py` source is archived via repository + DOI, not duplicated in `supplement/`. HISTORICAL
prototypes are retained for reference only and must not be cited as manuscript results.

## 5. Phase B — calibration, data layers and how to rerun

Three layers:
- **L1 external measured raw** (AERPAW, Mendeley CIR v2, Azure trace, self-collected UWB) —
  upstream licences, raw material in `data_raw/` gitignored and not redistributed.
- **L2 calibrated / derived** — `channel_calib.json` (`data_mode="analytic-model-evaluation"`),
  `fading_calib.json` (`data_mode="simulated"`), `calib_official.json`,
  `mendeley_cir_calibration_input.json`, `azure_trace_demand.json`.
- **L3 simulation / aggregate results** — `ablation.csv`, `opt_gap_3gpp.*`,
  `convergence_multistart_*`, and the figures.

Calibration actions: PL offset -1.7 dB from Mendeley applied to the **ULA-LOS branch only**
(`channel_3gpp.py:139`); delay spread 104 ns chosen so the simulated PDP RMS matches the measured
33.9 ns median via Monte-Carlo ratio 0.327102; K kept at the model value 7 dB (the Mendeley
per-snapshot K is diagnostic only, **not written back**; `estimated_k_dB_synthetic_series=11.244` is
a synthetic-series moment estimate). Rerun order: raw-extraction scripts -> `make_channel_fig.py` /
`make_fading_fig.py` / `calibrate_official_fading.py` -> `sim_analysis_3gpp.py` -> `opt_gap_3gpp.py`
-> validation scripts. Latency is wall-clock and will differ on your machine; J is deterministic.

Known limitations: the two campaigns imply ~1.7 dB different path-loss offsets (the PL offset
improves Mendeley agreement but worsens AERPAW validation: bias -0.024 -> +1.502 dB, RMSE 5.392 ->
5.594 dB); Mendeley 10/15 m altitudes are below the simulated 50-150 m; open-field-to-urban
extrapolation and the FM proxy are scope limits. The current seed-0 curve differs from the pristine
single run by 2.139e-9 after the PL-offset change (recorded in `seed0_reference`, not a hard assert).

## 6. Requirements

Frozen environment (`requirements-frozen.txt`): Python 3.13.14, cvxpy 1.9.2, CLARABEL 0.11.1,
numpy 2.5.2, scipy 1.18.0, matplotlib 3.11.1. `requirements.txt` / `environment.yml` list only
code-verifiable packages with exact pins left as `AUTHOR TODO`; do not invent versions. Reproduce
in the original runnable environment; cvxpy 1.9.3 / CLARABEL 0.11.1 in `.venv_exp` is a **separate
verification re-run**, not the pin. Minimal install: `pip install numpy scipy matplotlib cvxpy`
(CLARABEL ships with CVXPY).

## 7. Reported numbers -> authoritative sources

| Number | Source |
|--------|--------|
| v5 20.41 ms mean (p95 39.62), v4 248.91 ms; 12.2x | `ablation.csv` (single wall-clock run) |
| J v4/v5/ref 0.55126 / 0.57614 / 0.55259 | `opt_gap_3gpp.json::mean_J` |
| 17.1x gap-run speedup; lat 241.38 / 14.09 / 1542.21 ms | `opt_gap_3gpp.json` (different run) |
| gap -0.19% / +4.29%, acc cost +4.51% | `opt_gap_3gpp.json` (single-trajectory, 30-round ref) |
| AERPAW n=136,987, bias +1.502 dB, RMSE 5.594 dB, LOS RMSE 5.646 | `aerpaw_validation.json` / `aerpaw_validation_detail.json` |
| Multi-start J_final 0.547990 +/- 0.000931 (ddof1), 150/600 solver failures, 2 monotone violations | `convergence_multistart_summary.json` |
| Azure demand pre-clip 46 -> post-clip 40.95 Mb/s, 166/200 cells at bounds | `azure_trace_demand.json` |
| Delay spread 104 ns (ratio 0.327102, measured median 33.9 ns); estimated K 11.244 | `fading_calib.json` |

Caveats: latency is wall clock and fluctuates (same-config v5 means 14-23 ms across runs; do not
claim a per-step hard guarantee); the gap numbers are single-trajectory; the multi-start products
are a separate verification run and are not the original figure bytes. No file named
`convergence.csv` / `solver_status.csv` / `solver_events.csv` exists.

## 8. Citations

Cite the manuscript using `CITATION.cff`; cite the Dryad AERPAW, Mendeley CIR and Azure trace
sources under their original terms. AI-assisted English editing: WorkBuddy v5.11.3 (author-reviewed).

## 9. License & contribution

Code MIT; our curated CSV/JSON data CC0-1.0; upstream data under original licences. The multi-start
pair in `supplement/` is a byte-identical copy of `paper/data/`. Author action items: article DOI,
Zenodo DOI, repository URL, ORCID confirmation, original-environment versions, source attribution
for `measured_tracks.json`, and all manuscript TODO declarations. No commit was made; the git tree
is intentionally left dirty.

## Directory index

`README.md` (this file), `CITATION.cff`, `LICENSE`, `requirements.txt`, `requirements-frozen.txt`,
`environment.yml`, `provenance.md`, `SUPPLEMENT_MANIFEST.md`, `data_availability_draft.md`,
`parse_mendeley_cir.py`, and `supplement/` (13 CSV/JSON files).
