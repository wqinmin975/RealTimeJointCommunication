# `repro/supplement/` manifest (Phase B final, 2026-12-15/16)

This directory holds **only machine-readable CSV/JSON** inputs and aggregated results that back the
IEEE TVT manuscript figures and tables. PDF, fonts (`.pfb/.tfm/.map/.fd`), images, `.tex`, `.pyc`,
`.zip` and `.md` are excluded (documentation lives in `repro/` itself).

**Measured 2026-12-16: 13 files, 329,668 B = 0.3144 MiB.** Largest single file 203,363 B
(`measured_tracks.json`); every file is far below 30 MB and the total is far below 50 MB
(IEEE `Data_S1.zip` budget <= 30 MB).

Licence: our own curated CSV/JSON (including the UWB-derived `measured_tracks.json`) are **CC0-1.0**;
the upstream AERPAW (Dryad 10.5061/dryad.2ngf1vj4r), Mendeley CIR (10.17632/8p6r8ft4fz.2, CC BY 4.0)
and Azure trace (CC BY 4.0) data remain under their original licences and are **not redistributed**
in raw form. See `data_availability_draft.md`.

---

## 1. Per-file list (final size / SHA-256 / source / role)

SHA-256 is of the file as shipped. UTC timestamps are the producing run's own metadata where present.

| File | Bytes | SHA-256 | data_mode | Source script / producer | Supports |
|------|-----:|---------|-----------|--------------------------|----------|
| `ablation.csv` | 628 | `13f0fab25d01c36af9bc9e7b7af5f1489643ea9ac4947a9de52bba5563c8b811` | simulation aggregate | `sim_analysis_3gpp.py` `main()` -> `run_variant()`, write at `:892` | Tab. latency/ablation, Fig. ablation; v4 248.91 ms, v5 20.41 ms, 12.2x, 50 ms attainment |
| `opt_gap_3gpp.csv` | 2,712 | `3a1a0f0810cfc40f94892df64aa69c12b138399c7d9249127ee95d44477916f2` | simulation aggregate | `opt_gap_3gpp.py` `np.savetxt` | Fig. gap curves; columns `step,J_v4,J_v5,J_ref,gap_v4_pct,gap_v5_pct,acc_gap_v5_v4_pct`, 40 steps |
| `opt_gap_3gpp.json` | 1,002 | `6cab1958d9b902c5a7eda30fbb45936e4bdb1d92bb343d2515b47e2a290f5b05` | simulation aggregate | `opt_gap_3gpp.py` | Tab. gap; J 0.55126/0.57614/0.55259, +4.51% acc cost, 17.1x gap-run speedup |
| `aerpaw_validation.json` | 927 | `d97c479173cbc19722d8ca0b3b6f060ce4515051c9587174483b235477e66203` | `measured` | `validate_aerpaw.py::validate()` -> `main()` | Abstract / Fig. AERPAW; n=136,987, bias +1.502 dB, RMSE 5.594 dB, LOS RMSE 5.646 dB |
| `aerpaw_validation_detail.json` | 3,612 | `7abc059bce2ea54955cc26cbbbea866769193e4d1b4d23e9139bfba5429db744` | `measured` | `aerpaw_validation_detail.py` | Fig. AERPAW per-flight / per-distance / slope detail; recompute needs Dryad CSVs |
| `channel_calib.json` | 1,614 | `fe162c97561ba9c3842c77d3cbc6fc32865fabbfc0b804bc05a6ef3917a469fc` | `analytic-model-evaluation` | `make_channel_fig.py` | Fig. channel calibration; 3.5 GHz PL/rate with PL offset -1.7 dB; analytic model output, not measured |
| `fading_calib.json` | 1,609 | `6b982b72d8eb15d2b021a6cee33d216be403337c3a30bc73f1a63cd767a28abf` | `simulated` | `make_fading_fig.py` | Fig. fading; ds 104 ns, rate mean 43.81/sd 8.66/CV 0.198, K=7 model, estimated K 11.244 (synthetic diagnostic only) |
| `calib_official.json` | 1,626 | `358258276ced46d94f2081ce54be3af2778197418ae8855b12d964e947cd37fa` | official-model cross-check | `calibrate_official_fading.py` | Official CDL-D/A + self-written ULA-Los/NLOS K & CV; trajectory rates 66.64/64.01/65.77 Mb/s |
| `convergence_multistart_traces.csv` | 20,992 | `1ac35b2195a88bb14af41610f55d3181e257052a3d6709132dc896dd522543c8` | simulation trace | `sim_analysis_3gpp.py --multistart` -> `paper/data/` | Fig. convergence verification; `seed,block_index,J`, 800 data rows = 5 seed x 160 blocks |
| `convergence_multistart_summary.json` | 36,069 | `6bd2aaa63699cc0663ccc06fa88daaa6cf312ffcfddd5e66499ff32d0cff05d6` | simulation aggregate | same -> `paper/data/` | Multi-start stats; J_final mean 0.547990, std(ddof1) 0.000931, solver_fail 150/600, mono violations 2, conv(1e-3)=1.0 |
| `measured_tracks.json` | 203,363 | `bd31d8879ef6fd2001768c6f9e95fe91a07cdcfa006f7b7227c9ccb26889d979` | derived-from-external-UWB | `extract_measured_tracks.py` (external `E:\data` `.pkl`) | Mobility input for `load_trace_demand` speed profile; raw UWB source not shipped |
| `azure_trace_demand.json` | 8,047 | `3fd3f1529e26755d346ab05dd2d7f6bae1cc0d7f904db42a42980ad29cfe7e6d` | trace-shaped proxy | `azure_trace_demand_gen.py` | (40,5) demand proxy consumed by `load_trace_demand()`; pre-clip 46, post-clip 40.95 Mb/s, 166/200 at bounds |
| `mendeley_cir_calibration_input.json` | 47,467 | `55d32a10ce3f7ca883d7e70db29bd15b41baf31ca79e28517fa32baaace57d27` | `L1 external raw -> L2 derived` | `repro/parse_mendeley_cir.py` | Mendeley CIR v2 hashed raw inventory + fitted PL offset / RMSDS; application status recorded in `application_status` |

**TOTAL = 329,668 B = 0.3144 MiB (13 files).**

---

## 2. Source-vs-copy consistency (verified 2026-12-16)

The 8 root products and the 2 `paper/data/` products were copied into this directory and verified
byte-identical (SHA-256 equal) to their sources:

- `ablation.csv`, `aerpaw_validation.json`, `aerpaw_validation_detail.json`, `calib_official.json`,
  `channel_calib.json`, `fading_calib.json`, `opt_gap_3gpp.csv`, `opt_gap_3gpp.json` <- repo root;
- `convergence_multistart_summary.json`, `convergence_multistart_traces.csv` <- `paper/data/`.

`measured_tracks.json` matches the root copy. `azure_trace_demand.json` and
`mendeley_cir_calibration_input.json` are curated in place (the latter gained `application_status`
and 6 `scope` strings renamed from the old `fading_calib.json::measured_k_dB=11.2443` key to
`estimated_k_dB_synthetic_series`; no pre-existing numeric value changed).

Multi-start provenance: `summary.json` self-reports
`utc_timestamp=2026-12-15T07:28:04.476958+00:00`, `seeds=[0,1,2,3,4]`, `per_seed=5`, and
`figure_integrity.committed_figure_written_by_this_run=false` (the run did not touch
`paper/figs/`). Its `seed0_reference` records that the refactored seed-0 curve no longer matches the
pristine single run within 1e-9 (`max_abs_diff=2.139e-9`, `matches_within_1e-9=false`) after the
Phase B PL-offset change to the channel; this is recorded, not asserted as a failure. Refer to these
files as a "multi-start convergence verification", not as the original figure's raw bytes.

---

## 3. Excluded files (not in supplement/)

| Excluded | Reason |
|----------|--------|
| `opt_gap.csv` | HISTORICAL prototype on an idealised free-space channel; not comparable to `opt_gap_3gpp.py` |
| `convergence_multistart_summary.md` | human-readable document, not machine-readable; kept in `paper/data/` |
| `*.png`, `*.pdf`, fonts, `*.tex/.cls/.sty`, `*.pyc`, `*.zip`, `*.tar.gz` | typesetting/images/archives, not raw data |
| AERPAW `f10.csv..f13.csv` | 17 GB raw package not shipped; authors download from Dryad 10.5061/dryad.2ngf1vj4r |
| `data_raw/` (Mendeley `.mat`, Azure caches) | L1 upstream raw data, gitignored, not redistributed |
| `.py` source | archived via repository + DOI; `azure_trace_demand_gen.py` and `repro/parse_mendeley_cir.py` are reproduction scripts, not data |

---

## 4. `aerpaw_validation.json` note

`rmse_nlos_db` is JSON `null` (not a bare `NaN`): `frac_model_los=1.0` at the operating point, so the
NLOS-subset RMSE is undefined. The curation-added fields `data_mode="measured"`,
`is_real_measurement=true`, `measurement_source_doi`, `rmse_nlos_db_note` and `provenance_note` do not
alter any measurement value. `validate_aerpaw.py --demo` writes only `*_demo.*` files marked
`data_mode="synthetic-demo"` and can never overwrite the measured artifact.

---

## 5. Re-run self-check (after authors add/remove files)

Print per-file and total size; assert `<= 50 MB total`, `<= 30 MB each`, and only `.csv`/`.json`;
strict-parse each `.json` with `json.load(..., parse_constant=raise)`. See `repro/README.md` for the
snippet. This run: **13/13 files present, all JSON strict-parsed, all CSV parsed, size/type asserts passed.**
