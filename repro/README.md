# Reproduction package — *Real-time joint communication–compute scheduling for split foundation-model inference in UAV edge networks*

This directory is the **authoritative reproduction package** for the manuscript submitted to
**PeerJ Computer Science**. PeerJ CS requires that all code and raw data needed to reproduce the
results be available at submission. Supplementary files are limited to **≤ 50 MB total, ≤ 30 MB per
file, and must be machine-readable (CSV/JSON)**; PDF, PPT, images, fonts, `.tex`, `.pyc` and similar
assets do not count as raw data.

> **This file is the single authoritative entry point.** The top-level [`README.md`](../README.md)
> is a short orientation page; an earlier version of it was a historical prototype document that
> described the v1–v5 toy scripts as the main method. That description is obsolete and does not
> represent the manuscript pipeline (see [Code Information](#4-code-information)).

---

## 1. Title

- **Project / archive:** Simulation code, machine-readable datasets and provenance for the manuscript
  *"Real-time joint communication–compute scheduling for split foundation-model inference in UAV
  edge networks"*.
- **Authors (resubmission list):** Chen Chuxiang, Wang Zixin, Han Liang, Pei Fenggui,
  Wang Qinmin (corresponding), Sun Yuming.
- **Journal:** PeerJ Computer Science.
- Machine-readable citation metadata is in [`CITATION.cff`](CITATION.cff). Repository URL, Zenodo
  release DOI and article DOI are `AUTHOR TODO` and must be supplied before deposit — they are not
  invented here.

## 2. Description

### Read this first — authoritative scope

- **`sim_analysis_3gpp.py` is the single authoritative generator** of every figure and table in the
  current manuscript (3GPP TR 38.901 channel + measured ground-vehicle UWB mobility profile).
- **`sim_analysis.py` and `hrl_airborne_fm_v1.py` … `v5.py` (and `opt_gap.py` / `opt_gap.csv`) are
  HISTORICAL toy prototypes.** They were run only on an idealized free-space channel `G0/(d²+ε)`;
  they are **not** the manuscript pipeline and must not be cited as manuscript results.
- **`validate_aerpaw.py --demo` is a SYNTHETIC self-consistency demonstration.** Its numbers (e.g.
  n = 2000, RMSE 5.51 dB) must never be confused with the real measured validation (Dryad
  doi:[10.5061/dryad.2ngf1vj4r](https://doi.org/10.5061/dryad.2ngf1vj4r), **136,987 measured
  path-loss samples, bias −0.02 dB, RMSE 5.4 dB**). Demo outputs are isolated by output-file naming
  and an embedded JSON marker (see [Dataset Information](#3-dataset-information)).
- **Environment provenance:** exact software versions are pinned in
  [`requirements-frozen.txt`](requirements-frozen.txt) (see [Requirements](#6-requirements)). The
  multi-start verification products were generated in a **separate re-run** on 2026-11-12, not in the
  original figure-generation run; this distinction is preserved throughout.

The manuscript studies real-time joint communication–compute scheduling for split foundation-model
(FM) inference over UAV-borne edge networks. The reported solver is an accelerated SCA–BCD scheduler
with model predictive control, DPP-compliant pre-built linearizations, closed-form bandwidth and
split/quantization/early-exit updates, and CLARABEL cone programs for power and UAV position.

The remainder of this document maps every reported number to its source script and function, records
four mandatory caveats, lists the machine-readable data set, and consolidates all remaining author
action items.

## 3. Dataset Information

### External measured data (AERPAW)

- The real AERPAW data set is **Dryad doi:[10.5061/dryad.2ngf1vj4r](https://doi.org/10.5061/dryad.2ngf1vj4r)**,
  *"Air-to-Ground Channel Sounding and Path Loss Measurements at 3.4 GHz."* The processed per-flight
  CSVs `f10.csv` … `f13.csv` are packaged in a **17 GB `data.tar.gz`**; single-file endpoints require
  a session cookie, and the package exceeds the 50 MB / 30 MB supplementary limits, so it is **not
  shipped** with the supplement. Download and unpacking steps are in
  [`../aerpaw_data/README.md`](../aerpaw_data/README.md).
- The supplement ships only **aggregated results** (`aerpaw_validation*.json`, `channel_calib.json`,
  `fading_calib.json`, `calib_official.json`, `opt_gap_3gpp.*`, `ablation.csv`, `measured_tracks.json`)
  plus the multi-start convergence traces.
- **UWB mobility obstacle downgraded:** `sim_analysis_3gpp.py::load_measured_speed_profile()`
  reads only the in-repo `measured_tracks.json` (≈ 203 KB, shipped) and has a constant-speed fallback;
  the main simulation does **not** read `E:\data`. The external `E:/data/eee_{01,02,03}` is needed
  only to re-run `extract_measured_tracks.py` (the offline extraction). Wording: *derived speed
  statistics ship with the repository; `E:\data` is needed only to re-run the extraction script*.
  The shipped derived `measured_tracks.json` is **CC0-1.0**; its `summary.source` is still a bare path
  `E:\data\eee_{01,02,03}` with **no DOI / citation declaration** — `AUTHOR TODO`.
- **UWB track-count check (`AUTHOR TODO`, not silently reconciled):** an audit note claimed the
  shipped JSON had "4 tracks / 1195 rows" versus 6 tracks in the manuscript. Verified: the in-repo
  `measured_tracks.json` has **12,134 lines / 203,363 B**, `summary.n_tracks = 6`,
  `n_rounds_total = 1992`, `ranging_error.*.err_median_m = 0.055`, and `tracks` has 6 keys
  (`eee_01/02/03` × `tag200/201`). This matches `../paper/manuscript_access.tex:863–864` and
  `../paper/manuscript_peerj.tex:786–787` ("6 tracks, 1992 ranging rounds, 0.055 m median"). No
  4-tracks / 1195-rows artifact exists anywhere in the project; **there is no 4-vs-6 inconsistency**.
  Still `AUTHOR TODO`: add a source DOI / citation to `summary.source`; if the lead removes these
  counts from the manuscript scope text, state the reason (the measured data are 6 tracks).
- **Per-flight AERPAW CSV redistribution (`AUTHOR TODO`):** `f10..f13.csv` are ≈ 20 MB each and
  could technically be included (still ≤ 50 MB total / ≤ 30 MB per file), but their redistribution is
  governed by the **original Dryad licence of the upstream AERPAW data** and is not asserted here —
  nothing has been copied or published. The authors must decide whether to deposit a documented
  machine-readable subset (Data S1).

### Supplementary Data S1 (machine-readable, shipped)

`repro/supplement/` contains only CSV/JSON inputs and aggregated results. The authoritative
per-file list, sizes, source scripts and supported figures/tables are in
[`SUPPLEMENT_MANIFEST.md`](SUPPLEMENT_MANIFEST.md); the numeric-value-to-script map is in
[`provenance.md`](provenance.md). The shipped files are:

| File | Role | Supports |
|------|------|----------|
| `measured_tracks.json` | input | measured UWB mobility → all ablation/convergence results |
| `ablation.csv` | aggregated result | latency table, ablation figure; 13.3 / 227 ms, 17.1×, 50 ms attainment |
| `opt_gap_3gpp.csv` | per-step figure data | optimality-gap figure curves |
| `opt_gap_3gpp.json` | aggregated result | 0.06% / 21.7% gaps, mean J, mean_lat_ms |
| `aerpaw_validation.json` | measured aggregate | 136,987 samples, bias −0.02 dB, RMSE 5.4 dB |
| `aerpaw_validation_detail.json` | measured detail | per-flight / per-distance bins, single-slope fit |
| `channel_calib.json` | figure source | 3.5 GHz path-loss / achievable-rate table |
| `fading_calib.json` | figure source | shadowing / fast-fading calibration |
| `calib_official.json` | calibration | small-scale Rician K vs. 5G Toolbox |
| `convergence_multistart_traces.csv` | convergence traces | subsequent multi-start convergence verification |
| `convergence_multistart_summary.json` | aggregated result | multi-start statistics + solver-failure definitions + environment metadata |

**Excluded** (not in `supplement/`): PDF, fonts (`.pfb/.tfm/.map/.fd`), PNG/JPG, `.tex/.cls/.sty`,
`.pyc`, `.zip`, `.md`, the 17 GB raw AERPAW CSV, historical `opt_gap.csv`, and `.py` source (archived
via repository + Zenodo DOI, not duplicated here).

Size/type self-check (re-run after adding or removing files):

```bash
python - <<'PY'
from pathlib import Path
d = Path("repro/supplement")
files = sorted(p for p in d.iterdir() if p.is_file())
total = 0
for p in files:
    s = p.stat().st_size
    total += s
    assert s <= 30 * 1024 * 1024, f"file over limit: {p.name} {s}"
    print(f"{s:>10d} B  {p.name}")
assert total <= 50 * 1024 * 1024, f"total over limit: {total}"
print(f"TOTAL {total} B = {total/1024/1024:.3f} MiB  (<=50 MB OK)")
allowed = {".csv", ".json"}
for p in files:
    assert p.suffix.lower() in allowed, f"disallowed file type: {p.name}"
print("File-type check OK (.csv/.json only)")
PY
```

### Synthetic / measured isolation (implemented and runtime-verified)

- Real runs write `aerpaw_validation.json` / `.png`; **`--demo` writes `aerpaw_validation_demo.json`
  / `.png`**.
- If `--demo` is explicitly asked to write a real output name (`--out-json aerpaw_validation.json`
  or `--out-png aerpaw_validation.png`), it exits with an error and never overwrites.
- Every JSON output carries `data_mode` (`"measured"` / `"synthetic-demo"`) and `is_real_measurement`
  (bool); demo outputs additionally carry a `notice` stating "SYNTHETIC … NOT measured … do NOT cite".
- All JSON use `allow_nan=False` strict serialization; non-finite floats map to JSON `null`.
- Runtime check on the curation machine: `python validate_aerpaw.py --demo` produced only `*_demo.*`;
  the SHA-256 of the real `aerpaw_validation.json` was unchanged; both guard tests exited with code 1
  as expected.

### Hard-coded external paths → `--csv-dir` (fixed)

`aerpaw_validation_detail.py` and `make_aerpaw_paper_fig.py` previously hard-coded `E:/AERPAW/ds32/data`;
this is now a `--csv-dir` argument, with the old value kept only as a documented default
(`DEFAULT_CSV_DIR`) plus an `AUTHOR TODO`. `validate_aerpaw.py` already had `--csv-dir`.
`calibrate_official_fading.py` (`D:/matlab_work/cdl_data.json`) and `extract_measured_tracks.py`
(`E:\data`) still depend on external raw sources — **not changed** — but their derived products are
shipped in `supplement/` and the raw sources are marked UNVERIFIED.

## 4. Code Information

### Authoritative scripts (script → command → outputs)

All commands run from the repository root `airborne_fm_sim/`. Paths under `paper/figs/` are the
figures cited by the manuscript.

| # | Script | Role | Exact command | Outputs |
|---|--------|------|---------------|---------|
| A1 | `../sim_analysis_3gpp.py` | **Authoritative main generator**: 3GPP TR 38.901 UMa/ULA-LoS channel + SCA–BCD / MPC ablation on measured UWB speed profile | `python sim_analysis_3gpp.py` | `paper/figs/convergence.png`, `ablation.png`, `mpc_evolution.png`, `v3_evolution.png`, `v4_evolution.png`, `v5_warmstart.png`; `ablation.csv`; parameter constants in §7 |
| A1b | `../sim_analysis_3gpp.py` (multi-start) | 5-seed multi-start convergence statistics (added by exp-worker, replacing the single-trajectory statement) | `python sim_analysis_3gpp.py --multistart --seeds 0 1 2 3 4 --rounds 40` | `../paper/data/convergence_multistart_traces.csv`, `../paper/data/convergence_multistart_summary.json` (and `…_summary.md`) |
| A2 | `../channel_3gpp.py` | 3GPP TR 38.901 path loss / LoS probability / channel gain **library module** (`path_loss_db`, `los_probability`, `calibrate`); no standalone CLI; imported by A1/A3/A4/A5 and figure scripts | e.g. `python -c "import channel_3gpp as c; print(c.calibrate())"` | no standalone file; calibration in `channel_calib.json` |
| A3 | `../opt_gap_3gpp.py` | two-tier optimality-gap decomposition on the manuscript's 3GPP channel (replaces `opt_gap.py`) | `python opt_gap_3gpp.py` | `opt_gap_3gpp.csv`, `opt_gap_3gpp.json`, `paper/figs/opt_gap.png`, `opt_gap_bar.png` |
| A4 | `../validate_aerpaw.py` | **real measured** AERPAW large-scale path-loss validation | `python validate_aerpaw.py --csv-dir <dir> --out-json aerpaw_validation.json --out-png aerpaw_validation.png` | `aerpaw_validation.json`, `.png`; supports 136,987 / −0.02 dB / 5.4 dB |
| A4d | `../validate_aerpaw.py` (demo) | **SYNTHETIC self-check, not measured** | `python validate_aerpaw.py --demo` | `aerpaw_validation_demo.json`, `.png` (never writes `aerpaw_validation.*`) |
| A5 | `../aerpaw_validation_detail.py` | measured breakdown by flight / distance bin / single-slope fit | `python aerpaw_validation_detail.py --csv-dir <dir>` | `aerpaw_validation_detail.json`, `.png` |

Auxiliary figure scripts (also authoritative, some require external raw data):

| Script | Command | Outputs | External input |
|--------|---------|---------|----------------|
| `../make_channel_fig.py` | `python make_channel_fig.py` | `channel_calib.json`, `paper/figs/channel_calib.png` | none (internal); imports `sim_analysis_3gpp` → needs CVXPY |
| `../make_fading_fig.py` | `python make_fading_fig.py` | `fading_calib.json`, `paper/figs/fading.png` | none; needs CVXPY |
| `../make_aerpaw_paper_fig.py` | `python make_aerpaw_paper_fig.py --csv-dir <dir>` | `paper/figs/aerpaw_measured.png` | AERPAW `f10.csv..f13.csv` (17 GB Dryad package) |
| `../channel_38901_fading.py` | library module (imported by A1) | none | — |
| `../calibrate_official_fading.py` | `python calibrate_official_fading.py` | `calib_official.json`, `.png` | external `D:/matlab_work/cdl_data.json` (MATLAB 5G Toolbox CDL export), **not shipped / UNVERIFIED** |
| `../extract_measured_tracks.py` | `python extract_measured_tracks.py` | `measured_tracks.json` | external `E:\data` UWB `.pkl`, **not shipped / UNVERIFIED**; its product `measured_tracks.json` ships in `supplement/` |

A2 and `channel_38901_fading.py` are library modules, not standalone generators. The **derived
products** of `calibrate_official_fading.py` and `extract_measured_tracks.py` (`calib_official.json`
/ `measured_tracks.json`) ship as machine-readable inputs, so recomputing manuscript numbers does not
require those external raw sources.

### Archival

`.py` source is archived via the **repository + a Zenodo DOI** (see
[`data_availability_draft.md`](data_availability_draft.md)); it is **not** duplicated in
`supplement/`, which holds only CSV/JSON inputs and aggregated results. Together these satisfy the
PeerJ CS requirement that all code and raw data be available at submission.

### HISTORICAL prototypes (not the manuscript pipeline — do not cite)

| File | Note |
|------|------|
| `../sim_analysis.py` | historical prototype on idealized free-space channel; it also writes `ablation.csv` and `paper/figs/{convergence,ablation}.png`, with CSV headers byte-identical to the 3GPP version — the source of the provenance uncertainty in §7, Caveat 2 |
| `../hrl_airborne_fm_v1.py` … `v5.py` | v1–v5 toy evolution prototypes (v5 = warm-start toy version); **not** the manuscript method |
| `../opt_gap.py` / `opt_gap.csv` | historical gap analysis on the free-space channel; `opt_gap_3gpp.py` documents that "the two are not comparable" |
| root `mpc_evolution.png`, `v3_evolution.png`, `v4_evolution.png`, `v5_warmstart.png`, `calib_official.png` | prototype / duplicate outputs; the manuscript uses only `paper/figs/` |
| top-level `README.md` | orientation page; an earlier revision described v1–v5 as the main method and is obsolete |

## 5. Usage Instructions

Run all commands from the repository root `airborne_fm_sim/`:

```bash
# Authoritative main generator (all manuscript figures/tables)
python sim_analysis_3gpp.py

# Subsequent multi-start convergence verification (5 seeds x 40 rounds)
python sim_analysis_3gpp.py --multistart --seeds 0 1 2 3 4 --rounds 40

# Optimality-gap decomposition
python opt_gap_3gpp.py

# Real measured AERPAW validation (requires Dryad CSVs)
python validate_aerpaw.py --csv-dir <AERPAW_csv_directory> \
    --out-json aerpaw_validation.json --out-png aerpaw_validation.png

# SYNTHETIC self-check demo (NOT measured data)
python validate_aerpaw.py --demo

# Measured AERPAW detail breakdown
python aerpaw_validation_detail.py --csv-dir <AERPAW_csv_directory>
```

Then follow [Dataset Information](#3-dataset-information) for the supplement self-check snippet and
for how to load the machine-readable inputs. To load Data S1 in Python, use the standard libraries:

```python
import csv, json
summary = json.load(open("repro/supplement/convergence_multistart_summary.json"))
with open("repro/supplement/ablation.csv", newline="") as f:
    rows = list(csv.DictReader(f))
```

## 6. Requirements

### Pinned software environment

The author-confirmed authoring environment (frozen in [`requirements-frozen.txt`](requirements-frozen.txt))
is:

| Package | Version |
|---------|---------|
| Python | 3.13.14 |
| CVXPY | 1.9.2 |
| CLARABEL | 0.11.1 |
| NumPy | 2.5.2 |
| SciPy | 1.18.0 |
| Matplotlib | 3.11.1 |

[`requirements.txt`](requirements.txt) and [`environment.yml`](environment.yml) list only packages
verifiable from the authoritative scripts' imports (`numpy`, `scipy`, `cvxpy`, `clarabel`,
`matplotlib`); `scipy` and `clarabel` are imported at the top of `sim_analysis_3gpp.py` solely to
record versions in the multi-start summary JSON and are CVXPY transitive dependencies, so
`pip install numpy cvxpy matplotlib` suffices. [`requirements-frozen.txt`](requirements-frozen.txt)
records the full frozen environment.

Minimal install:

```bash
pip install numpy scipy matplotlib cvxpy   # CLARABEL ships with CVXPY
```

### Provenance and reproduction caveats

- The exact versions above are the pinned authoring environment. The multi-start verification
  products (`convergence_multistart_*`) were generated in a **separate re-run** on 2026-11-12 in the
  isolated environment `.venv_exp` (that run's exact versions are recorded in those JSON files);
  they are **not** the run that generated the original submission figures.
- **"Edited" ≠ "reproduced" (layered conclusion).** The script curation changes were validated only
  by `py_compile` / `--help` syntax checks and by the `validate_aerpaw.py --demo` runtime check (which
  does not need CVXPY). The multi-start products are real, verified files (not UNVERIFIED / pending),
  but come from another re-run. The original figure-generation run (2026-10-07) and its exact
  environment remain UNVERIFIED until the authors run through in the original environment and
  confirm; this package does not claim that "edited" means "original results reproduced".

## 7. Methodology

### Reported numbers → authoritative sources (four mandatory caveats)

> **Line-number note:** `:NNN` references follow repro-audit's 2026-10-07 snapshot. exp-worker
> restructured `sim_analysis_3gpp.py` on 2026-11-12 (959 → 1423 lines), shifting line numbers;
> **locate by function name**. Old/new line-number cross-reference is in
> [`provenance.md`](provenance.md) ("line-number basis / drift"). `opt_gap_3gpp.py` is unchanged, so
> its line numbers remain exact.

| Manuscript value | Location | Authoritative source (script + function/line + data file) |
|------------------|----------|-----------------------------------------------------------|
| **13.3 ms** (v5 mean decision latency, p95 14.4 ms, 100% < 50 ms) | abstract; latency/ablation tables | `ablation.csv` row `v5` ← `sim_analysis_3gpp.py::run_variant` |
| **227 ms** (v4 mean, p95 311 ms, 0% < 50 ms) | abstract; ablation table | `ablation.csv` row `v4` ← same |
| **17× / 17-fold** (227 / 13.3 ≈ 17.1) | abstract; tables | `ablation.csv` column `rel_lat_x` (v4 = 17.1) ← `sim_analysis_3gpp.py:884` |
| **50 ms** (hard real-time budget / attainment line) | abstract; ablation note | **design constraint, not a measurement**; literal `50.0` in `sim_analysis_3gpp.py` (`frac50`, `ax.axhline(50)`) |
| **0.06%** (convexification gap, v4 vs. 30-round reference mean; max 0.22%) | abstract; optimality-gap table | `opt_gap_3gpp.json: surrogate_gap_v4_pct.mean = 0.0620603…` ← `opt_gap_3gpp.py` (`gap_pct(J["v4"], J["ref"])`, `stat`) |
| **21.7%** (v5 acceleration cost mean; v5 vs. ref total gap mean) | gap table | `opt_gap_3gpp.json: acceleration_cost_pct.mean = 21.6637…` (= `surrogate_gap_v5_pct.mean = 21.7322…`); table note: 40-step per-drift mean |
| **136,987 samples / bias −0.02 dB / RMSE 5.4 dB (exact 5.39 dB)** | abstract; AERPAW figure | `aerpaw_validation.json` (`n_samples`, `bias_expected_db=-0.0238956`, `rmse_expected_db=5.391573`) and `aerpaw_validation_detail.json::ALL` ← `validate_aerpaw.py::validate()` / `aerpaw_validation_detail.py::main()` |
| Simulation parameter table | manuscript body | `sim_analysis_3gpp.py` constants (`AREA/ALT_RANGE/N_UAV=3/N_USER=5/F_CARRIER=3.5GHz/B_TOTAL=10MHz/P_MIN=0.01/P_MAX=1.0/V_MAX=10/H_MPC=3/DT=0.1/W_LAT=1.0/W_EN=0.3/W_ACC_BASE=2.0/MU_REG=0.5/DEMAND_LO=30/DEMAND_HI=62/seeds 2024,991`) + `channel_3gpp.py` (`F_HZ=3.5e9`, `G_TX_DBI=4`, `G_RX_DBI=2`, `B_REF_HZ=10e6`) + `channel_38901_fading.py` (σ_SF = 4 dB, corr = 37 m, K = 7 dB, 12 clusters) |

**Caveat 1 — two independent timing runs, do not silently unify (author ruling needed).**
`opt_gap_3gpp.json` timing (`mean_lat_ms` v4 = 225.7240400009323 / v5 = 14.610509999329224 ms)
comes from a different `run_variant` timing pass (`opt_gap_3gpp.py:87`); `ablation.csv`'s 227 / 13.3 ms
comes from another pass (`sim_analysis_3gpp.py:878`). These are two independent runs, not two revisions
of one measurement. The manuscript cites 227 / 13.3 / 17× from `ablation.csv`; the 225.724 / 14.6105
values are not cited as timing, and the speed-ups differ (≈ 17.1× vs ≈ 15.45×). **Requirement:** do not
merge, swap or average the two sets. The authors must decide which set the manuscript uses and state
in Data Availability / Methods that wall-clock timing varies by machine and run; the objective `J`
is fixed by seed and is consistent across runs (v4 ≈ 0.610, v5 ≈ 0.732, ref ≈ 0.610), whereas latency
is wall-clock and not comparable across runs.

**Caveat 2 — `ablation.csv` provenance is "high-confidence but unconfirmed."**
`ablation.csv` mtime is 2026-10-07 08:44:45, about 1.5 min later than `paper/figs/ablation.png`
(08:43:08) even though the CSV-writing code runs before the plotting code, and `sim_analysis.py`
(historical) writes byte-identical CSV headers to the 3GPP version. Therefore the only defensible
label is: **"high-confidence 3GPP version by content; generation process/time UNVERIFIED"** — do not
assert it is confirmed. (By contrast `paper/figs/convergence.png` provenance is reliable: mtime
08:43:09–08:43:14 in the 08:42–08:43 batch is unique to `sim_analysis_3gpp.py::main()`.)

**Caveat 3 — demo numbers must not pass as measured.** See [Dataset Information](#3-dataset-information)
and the description above. The only real measured numbers are the two `aerpaw_validation*.json` sets;
`--demo` products are isolated with a `_demo` suffix and `data_mode="synthetic-demo"`.

**Caveat 4 — multi-start products are "another re-run," not the original figure bytes.**
`../paper/data/convergence_multistart_*.{csv,json}` were really generated and strictly validated by
exp-worker on 2026-11-12 in `.venv_exp` (exact versions in those JSON `environment` / `software`
blocks — **not** the 2026-10-07 figure run, and not a version basis for the original environment).
These are verified real files (not UNVERIFIED / pending) but still another re-run. The original
`convergence.png` per-point bytes were never written to disk (UNVERIFIED); however the
single-trajectory curve's machine-readable underlying data is now recoverable: all 160 rows with
`seed=0` in `convergence_multistart_traces.csv` / `per_seed_traces["0"]` in the summary, verified
bit-for-bit by an independent re-run of the unmodified original file (`max|ΔJ| = 0.0`). There is **no**
standalone `convergence.csv` / `solver_status.csv` / `solver_events.csv` — do not look for or list them.
Refer to these as a "subsequent multi-start convergence verification," not as original `convergence.png`
bytes; `--multistart` does not overwrite `paper/figs/`. See `provenance.md` §D.

Three conflicts with the manuscript wording (`AUTHOR TODO` / for the lead to rule):

- The 5-seed verification discloses **148 solver failures in 600 solver calls (24.7%)** (29–31 per
  seed out of 120), **100% concentrated in the UAV-position feasibility block** (CLARABEL
  SolverError / infeasible / infeasible_inaccurate / user_limit), previously swallowed by
  `except Exception: pass`; **the UAV position is not updated on failure**; a further **22
  `optimal_inaccurate` cases were treated as success** by the original code. Per-seed counts are in
  the summary's `per_seed[].solver_failures_total / solver_exceptions / solver_nonoptimal /
  solver_calls`. Therefore this package makes **no "clean / monotone convergence" claim**.
- Resolved in the final manuscript: an earlier draft claimed a monotone convergence curve and stated
  that multi-start statistics remained future work; both statements have been removed from
  `../paper/manuscript_peerj.tex`, which now reports the completed five-seed verification together
  with an honest disclosure of the solver-failure count.
- The manuscript's 0.06% / 21.7% gaps come from `opt_gap_3gpp.py` with `REF_ROUNDS=30`, a **single
  run per variant, no restarts** — i.e. **single-trajectory**, not multi-start support; its
  `run_variant` path also has silent fallback and solver status not written separately → UNVERIFIED.

### Solver behaviour on failure (code fact)

When a Block-C (UAV-position) solver call raises, the code counts the failure and does **not** update
the UAV position; it reuses `uavs_prev`. On Block-A (power) exceptions the previous `p` is retained;
on the l/q/e update exceptions the values fall back to `(3.0, 9.0, 0.5)`. There is **no** logic that
re-evaluates Blocks A/B at a projected position after a failure. `OPTIMAL_INACCURATE` is counted as a
success; `user_limit` is counted as a failure; a "solver failure" means an exception or a non-optimal
status.

## 8. Citations

If you use this software or data, cite the manuscript and the archived release. Machine-readable
metadata is in [`CITATION.cff`](CITATION.cff); fill its `AUTHOR TODO` fields (ORCID, version, release
date, licence, Zenodo DOI, repository URL, article year/DOI) before deposit.

- Underlying article: Chen Chuxiang, Wang Zixin, Han Liang, Pei Fenggui, Wang Qinmin (corresponding),
  Sun Yuming. *"Real-time joint communication–compute scheduling for split foundation-model inference
  in UAV edge networks."* **PeerJ Computer Science** (year and DOI: `AUTHOR TODO`).
- Measured data set: Gürses, A., & Sichitiu, M. L. (2026). *Air-to-ground channel sounding and path
  loss measurements with a UAV at 3.4 GHz.* Dryad,
  doi:[10.5061/dryad.2ngf1vj4r](https://doi.org/10.5061/dryad.2ngf1vj4r).
- Software dependencies (CVXPY, CLARABEL) and related work are cited in the manuscript bibliography
  (`../paper/manuscript_peerj.tex`). Third-party code/data are referenced by persistent identifier
  where applicable; repository/Zenodo and Dryad DOIs are supplied before submission.

## 9. License & Contribution Guidelines

- **Licence:** the **code** (`.py` source) is released under the **MIT licence**; the **data** — all
  CSV/JSON in [`supplement/`](supplement/), including the self-collected UWB-derived
  `measured_tracks.json` — are released under **CC0-1.0**. See [`LICENSE`](LICENSE).
- **Contributions:** the reproduction package is curated by the authors. Machine-readable results in
  [`supplement/`](supplement/) are curated snapshots — do not edit them directly; the multi-start pair
  is a byte-identical copy of `../paper/data/`. Corrections should be reported through the repository
  issue tracker. Author contributions, competing interests, ethics and funding statements are declared
  in the manuscript (`../paper/manuscript_peerj.tex`) and remain author action items.
- **Data reuse:** the upstream AERPAW measured data set remains governed by its **original licence at
  the Dryad deposit** (doi:[10.5061/dryad.2ngf1vj4r](https://doi.org/10.5061/dryad.2ngf1vj4r)); raw
  per-flight CSVs are not redistributed here. The UWB-derived `measured_tracks.json` is CC0-1.0 but its
  `summary.source` still needs a source citation (`AUTHOR TODO`).

### Author action items (all explicit placeholders in this package)

- `requirements.txt` / `environment.yml`: exact-version pins (the authoritative pins are recorded in
  `requirements-frozen.txt` and in §6).
- `CITATION.cff`: `authors[].family-names/given-names/orcid`, `version`, `date-released`, `title`,
  `doi`, `url`, `copyright-holder`, `year`, and the `license` field (code MIT / data CC0-1.0). The
  licence choice itself is already decided; `CITATION.cff` and `LICENSE` are synchronised by the lead.
- `LICENSE`: copyright holder and year (the licence choices — code MIT, data CC0-1.0 — are decided).
- `data_availability_draft.md`: Zenodo DOI, repository URL, Data S1 numbering and in-repo paths.
- Manuscript declaration sections (Funding Statement, Competing Interests, Author Contributions /
  CRediT, Ethics, Data and Code Availability) are complete in the final
  `../paper/manuscript_peerj.tex` — no remaining TODO.
- Download the 17 GB Dryad package; decide and deposit a documented per-flight CSV subset (subject to
  the upstream Dryad licence); confirm ORCID and affiliations.
- Rule on Caveat 1 (two independent timing passes); confirm the `ablation.csv` provenance wording in
  Caveat 2.
- Add a source DOI / citation to `measured_tracks.json::summary.source` (the derived JSON is CC0-1.0;
  redistribution of the raw UWB source is to be confirmed); re-check the 6-track count recorded in §3
  (consistent with the manuscript); if these counts are removed from the manuscript, state why.
- **Manuscript conflicts — resolved (historical):** the earlier monotone-convergence and
  deferred-multi-start claims are no longer in the final manuscript, which now reports the completed
  five-seed verification and an honest solver-failure disclosure; 0.06% / 21.7% are labelled
  single-trajectory, not multi-start support.
- Fill in the commit hash / release tag (the current tree is not a git repository). `../paper/data/`
  is frozen and the two `supplement/` copies are byte-identical — no refresh needed. **Only conditional
  trigger:** if the lead asks to write the per-block breakdown of the 148 failures into JSON/md,
  exp-worker re-runs (changing hashes/UTC) and notifies this package first, then the two copies are
  refreshed per `SUPPLEMENT_MANIFEST.md` §2 and re-verified (not currently a to-do).

---

## Directory index

```
repro/
├── README.md                  # this file (authoritative entry point)
├── requirements.txt           # import-verifiable dependencies
├── requirements-frozen.txt    # full frozen environment (exact versions)
├── environment.yml            # conda environment
├── CITATION.cff               # citation metadata (AUTHOR TODO fields; licence MIT/CC0-1.0 decided)
├── LICENSE                    # licence file (code MIT / data CC0-1.0; holder & year AUTHOR TODO)
├── provenance.md              # number/figure -> script+function+input+environment+commit map
├── data_availability_draft.md # Data and Code Availability paragraph draft (DOIs pending)
├── SUPPLEMENT_MANIFEST.md     # per-file supplement list and exclusions
└── supplement/                # machine-readable CSV/JSON (<=50 MB total / <=30 MB per file)
```
