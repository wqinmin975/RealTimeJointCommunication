# `repro/supplement/` manifest

PeerJ CS supplementary-file limits: **≤ 50 MB total, ≤ 30 MB per file, machine-readable (CSV/JSON)**.
This directory contains **only machine-readable CSV/JSON inputs and aggregated results**; PDF, fonts
(`.pfb/.tfm/.map/.fd`), images, `.tex`, `.pyc`, `.zip` and `.md` are excluded (`.md` documentation
lives in `repro/` itself).

Measured (2026-11-12): **11 files, 268,285 B = 0.2559 MiB**, far below both limits.

> **Data licence:** all CSV/JSON files in this directory, including the self-collected UWB-derived
> `measured_tracks.json`, are released under **CC0-1.0**. The upstream AERPAW measured data set
> (Dryad doi:[10.5061/dryad.2ngf1vj4r](https://doi.org/10.5061/dryad.2ngf1vj4r)) remains under its
> original Dryad licence; the raw per-flight CSVs are not redistributed here.

---

## 1. Per-file list (size / source script / supported figure)

| File | Size (B) | Type | Source script + function/line | Manuscript figure / table / value supported | Note |
|------|---------:|------|-------------------------------|---------------------------------------------|------|
| `measured_tracks.json` | 203,363 | input | `extract_measured_tracks.py:205` (derived from external `E:\data` UWB `.pkl`) | A1's measured kinematics `load_measured_speed_profile()` :194 → all ablation/convergence results | raw UWB source **not shipped / UNVERIFIED**; this derived JSON is the input needed for reproduction |
| `ablation.csv` | 604 | aggregated result | `sim_analysis_3gpp.py:892` (`main()` → `run_variant()` :878) | tab:abl, tab:lat, fig:ablation; 13.3 / 227 ms, 17.1×, 50 ms attainment | **provenance caveat retained**: see `provenance.md` §B (high-confidence 3GPP version by content, generation process/time UNVERIFIED) |
| `opt_gap_3gpp.csv` | 2,715 | per-step figure data | `opt_gap_3gpp.py:117` (`np.savetxt`) | fig:gap two curves; columns `step,J_v4,J_v5,J_ref,gap_v4_pct,gap_v5_pct,acc_gap_v5_v4_pct` | 40 steps (41 rows including header) |
| `opt_gap_3gpp.json` | 1,009 | aggregated result | `opt_gap_3gpp.py:138` | tab:gap, fig:gap_bar; 0.06%, 21.7%, mean_J, mean_lat_ms | `mean_lat_ms` 225.724 / 14.6105 belong to **another independent timing run**, see `provenance.md` §A |
| `aerpaw_validation.json` | 957 | measured aggregate | `validate_aerpaw.py::validate()` :99 → `main()` :276 | abstract / fig:aerpaw: 136,987, bias −0.02 dB, RMSE 5.4 dB | **real measured** (`data_mode="measured"`); bare `NaN`→JSON `null`, see §4 |
| `aerpaw_validation_detail.json` | 3,608 | measured detail | `aerpaw_validation_detail.py:143` | fig:aerpaw per-flight / per-distance bins / single-slope fit; `ALL` n=136987, bias −0.0239, rmse 5.3916 | needs the 17 GB Dryad raw CSVs to recompute |
| `channel_calib.json` | 1,140 | figure source | `make_channel_fig.py:126` | fig:chcalib (3.5 GHz path loss / achievable rate) | — |
| `fading_calib.json` | 707 | figure source | `make_fading_fig.py:106` | fig:fading (shadowing / fast-fading calibration) | — |
| `calib_official.json` | 1,629 | figure source / calibration | `calibrate_official_fading.py:205` | small-scale Rician K vs. official 5G Toolbox cross-check | raw source `D:/matlab_work/cdl_data.json` **not shipped / UNVERIFIED** |
| `convergence_multistart_traces.csv` | 21,004 | convergence traces | `sim_analysis_3gpp.py` (exp-worker's `--multistart`) → `paper/data/` | fig:conv subsequent multi-start convergence verification; columns `seed,block_index,J` (**800 data rows = 5 seed × 160 blocks**, contiguous block_index 1..160 per seed; + header = 801 rows). `seed=0` all 160 rows = original single-trajectory underlying data (see `provenance.md` §D) | **§2**: finalised snapshot; from the 2026-11-12 re-run |
| `convergence_multistart_summary.json` | 31,549 | aggregated result | same → `paper/data/` | multi-start convergence statistics (J_initial/J_final, convergence rounds, `solver_failures` definition) + environment/command metadata | **§2**: **one-time schema alignment** (30,758 → 31,549 B) then **finalised**, not continuously edited; not UNVERIFIED / pending |

**TOTAL = 268,285 B = 0.2559 MiB (11 files)** — largest single file 203,363 B (`measured_tracks.json`),
≤ 30 MB; total ≤ 50 MB.

---

## 2. Finalised-snapshot consistency (the two multi-start files, verified, not stale)

`convergence_multistart_*.{csv,json}` are **snapshot copies** of `paper/data/`, taken on **2026-11-12**
(`summary.json` self-reports `utc_timestamp = 2026-11-12T12:20:35.473633+00:00`). `paper/data/` is
**now finalised, no longer edited**: the earlier 30,758 → 31,549 B change was exp-worker's **one-time
schema alignment** (adding `rounds_to_1e-3` / `rounds_to_1e-2` / `solver_failures` / `label`
compatibility aliases to `per_seed` plus a top-level `environment` version block, to be consumed by
`paper/make_peerj.py::load_multistart()`), **not continuous editing**; that re-run's UTC is the
12:20:35.473633+00:00 above, matching the snapshot time.

**Verified (once by exp-worker and once by this package)**: both copies are **byte-identical** to the
finalised `paper/data/` products (`traces.csv` SHA-256
`dbe7d31a39a48240e2c4cc7d41423e579166df5e1529a1f2c7845293a924bbd7`, `summary.json`
`db049b65f68472d7007701c6456df1340e69aec7e472a8693d8a423064938707`), and pass strict validation:
`summary.json` `json.loads(parse_constant=reject)` OK, `seeds=[0,1,2,3,4]`, `per_seed=5`;
`traces.csv` **800 data rows**, header `seed,block_index,J`, all `J` finite. **No refresh needed.**
These products **really exist and are verified (not UNVERIFIED / pending)**, but come from
**exp-worker's re-run in the isolated virtual environment `.venv_exp`** (exact versions recorded in
those JSON `environment` / `software` blocks, **not** the 2026-10-07 run that generated the submission
figures, and **not** a version pin for the original submission environment).

`convergence.png`'s **original run** per-point bytes were never written to disk (UNVERIFIED); **but
the single-trajectory seed-0 curve's machine-readable underlying data is now recoverable**: the
`seed=0` all-160-rows in `traces.csv` / `per_seed_traces["0"]` in `summary.json`, verified **bit-for-bit**
by an independent re-run of the unmodified original file (`max|ΔJ|=0.0`). **There is no standalone
`convergence.csv` / `solver_status.csv` / `solver_events.csv`** — do not look for them or list them as
pending.

`summary.json` contains `per_seed` / `per_seed_traces` / `aggregate` / `definitions` / `software` /
`environment` / `command` / `utc_timestamp` / `seed0_reference` / `figure_integrity` plus the
compatibility fields above, and can be consumed directly by
`paper/make_peerj.py::load_multistart()` (`STATS_FILE = paper/data/convergence_multistart_summary.json`,
verified by exp-worker with real source to return non-None). This package's self-check only does strict
JSON parsing, **no schema assertions**.

**Function-name freeze** (confirmed by exp-worker, no planned renames; `provenance.md` line numbers
are stable when located by function name):
changed `solve_unaccel` / `convergence_experiment` / `main` (itself unchanged; only `__main__` gained
an argparse branch); added `run_convergence_multistart`, `_ORIGINAL_UAVS0`, `_poor_init`,
`_plot_convergence`, `_agg`, `_trace_metrics`, `_write_summary_md`; `run_variant` /
`FastSCASolver` unchanged.

**Conditional refresh trigger (only possible later change)**: as of finalisation, lead has **not**
asked to write the per-block breakdown of "all 148 failures in the UAV position block" into JSON/md.
If asked later, exp-worker will re-run (**changing hashes and UTC**) and **notify this package first**
to resynchronise the two copies; until then these two copies are finalised and need no action.

```bash
cp paper/data/convergence_multistart_traces.csv repro/supplement/
cp paper/data/convergence_multistart_summary.json repro/supplement/
```

Refer to these as a "subsequent multi-start convergence verification", not as the original
`convergence.png` underlying data bytes (see `provenance.md` §D).

---

## 3. Files explicitly excluded (not in supplement/)

| Excluded item | Reason |
|---------------|--------|
| `opt_gap.csv` | **HISTORICAL prototype** (`opt_gap.py`, idealized free-space channel); `opt_gap_3gpp.py` documents "the two are not comparable"; must not be mixed into manuscript aggregates |
| `convergence_multistart_summary.md` | `.md` document, not machine-readable data; kept in `paper/data/` |
| all `*.png` / `*.pdf` | PDF/PPT/images do not count as raw data and violate "CSV/JSON only" |
| fonts `*.pfb/.tfm/.map/.fd`, `*.tex/.cls/.sty` | typesetting assets, not data |
| `*.pyc` / `__pycache__/` | compiled cache |
| `*.zip` / `*.tar.gz` | archive containers; especially the AERPAW 17 GB `data.tar.gz`, which exceeds 50 MB / 30 MB |
| AERPAW per-flight `f10.csv..f13.csv` | **17 GB raw package not shipped** (`aerpaw_data/` contains only `README.md`); authors download from Dryad doi:[10.5061/dryad.2ngf1vj4r](https://doi.org/10.5061/dryad.2ngf1vj4r) or make a documented machine-readable subset (Data S1). Per-flight CSVs are ~20 MB, technically admissible (still ≤50 MB / ≤30 MB), but **redistribution is governed by the original Dryad licence of the upstream data and is not asserted here; this package did not copy or publish them** |
| `.py` source | code is archived via **repository + Zenodo DOI** (see `data_availability_draft.md`), **not duplicated in `supplement/`**; `supplement/` holds only CSV/JSON inputs and aggregated results |
| root historical prototype outputs `mpc_evolution.png` / `v*_evolution.png` etc. | historical prototype products; the manuscript uses only `paper/figs/` |

---

## 4. Note on the `aerpaw_validation.json` modification (to avoid misreading it as changed measurements)

- The original `rmse_nlos_db` was a **bare `NaN` token** (illegal JSON). Changed to **JSON `null`**
  (strict `json.loads` passes). Reason: `frac_model_los=1.0`, no NLOS subset, so that RMSE is undefined.
- Added 4 **provenance metadata fields**: `data_mode="measured"`, `is_real_measurement=true`,
  `measurement_source_doi="10.5061/dryad.2ngf1vj4r"`, `rmse_nlos_db_note` / `provenance_note`.
- **All measurement fields (`n_samples` / `bias_expected_db` / `rmse_expected_db` / `rmse_los_db` /
  `frac_model_los` / `source` / `f_hz`) were left value-for-value unchanged.**
- The demo product `aerpaw_validation_demo.*` never writes to this filename; its JSON carries
  `data_mode="synthetic-demo"` and a `notice`, keeping it separate from the measured values.

---

## 5. Re-run self-check (mandatory after authors add/remove files)

See the Python snippet in `repro/README.md` §"Dataset Information": it prints each file's size and the
total, asserts `<= 50 MB total` / `<= 30 MB each`, asserts only `.csv` / `.json` are present, and
strictly parses every `.json` (`json.load(..., parse_constant=raise)`, rejecting bare NaN/Infinity).

This run's self-check result: **11/11 JSON passed strict parsing, 3/3 CSV parsed, size and type
assertions all passed.**
