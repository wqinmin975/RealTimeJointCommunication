# Provenance map — manuscript values / figures -> script + function + input + environment + commit

Phase B final state. Numeric claims and figure/table values are those of the **IEEE TVT** manuscript
(`paper/manuscript_ieee_tvt.*`, read-only cross-check) and the authoritative products regenerated
2026-12-15/16. All `:NNN` line numbers are auxiliary: **locate by function name**, because
`sim_analysis_3gpp.py` was restructured (959 -> ~1530 lines) during reproducibility work.

## Legend and global premises

- **Status:** `TRACEABLE` = traceable to a script/function/data file; `PARTIAL` = partly traceable;
  `UNVERIFIED` = cannot be confirmed and must not be cited as established.
- **commit:** git HEAD at curation = `879108398a3df1e5bca63528b9d0f2bca509644e` (`8791083`,
  working tree dirty; no commit was made per instructions). `AUTHOR TODO`: fill the release tag once
  archived.
- **environment:** the frozen dependency list is `repro/requirements-frozen.txt`
  (Python 3.13.14, cvxpy 1.9.2, CLARABEL 0.11.1, numpy 2.5.2, scipy 1.18.0, matplotlib 3.11.1).
  The multi-start verification ran in the isolated `.venv_exp` (cvxpy 1.9.3 / CLARABEL 0.11.1),
  recorded in that product's `environment`/`software` blocks; that is a separate re-run, not a pin.
  `AUTHOR TODO`: confirm the exact original runnable environment.
- **Timing caveat:** all latency figures are single-machine `time.perf_counter()` wall-clock
  measurements and **fluctuate run to run** (same-config v5 means 14-23 ms across runs; 10/11 runs
  had 40/40 steps < 50 ms, 1/11 had 39/40 with a worst step 53.36 ms). Do not read `ablation.csv`
  and `opt_gap_3gpp.json` latency columns as two revisions of one measurement - they are different
  runs of the same code under wall-clock noise. J / objective values are deterministic.
- **Demo vs measured:** `validate_aerpaw.py --demo` is a SYNTHETIC self-check written only to
  `*_demo.*` files marked `data_mode="synthetic-demo"`; never cite it as the measurement.
- **No standalone `convergence.csv` / `solver_status.csv` / `solver_events.csv`** exist; the
  multi-start CSV/JSON in `paper/data/` are the equivalent machine-readable traces.

## 1. Numeric claim -> script / parameter / source

| Claim (final value) | Script + function / line | Input data | Environment | Status |
|---|---|---|---|---|
| v5 20.41 ms mean / 39.62 p95 / 100% <50 ms / J 0.576; v4 248.91 ms / 303.65 p95 / 0% / J 0.551 | `sim_analysis_3gpp.py` `main()` -> `run_variant()` :576, `frac50` :706, `rel_lat` :1438, CSV write :1446 | `ablation.csv`, `measured_tracks.json`, `azure_trace_demand.json` | frozen | TRACEABLE (wall-clock; timing caveat applies) |
| 12.2x v5/v4 speedup (ablation); 17.1x gap-run speedup | `sim_analysis_3gpp.py:1438`; `opt_gap_3gpp.py` mean_lat | `ablation.csv` (`rel_lat_x` v4=12.2); `opt_gap_3gpp.json` (241.38/14.09 ms) | frozen | TRACEABLE (two different runs, do not merge) |
| Optimality gap mean -0.19% (v4 vs 30-round ref), +4.29% (v5 vs ref); acceleration cost +4.51% (RMS 12.95 / MAE 7.75 / max 59.67) | `opt_gap_3gpp.py` `gap_pct()`, `surrogate_gap_*`, `acceleration_cost_pct` | `opt_gap_3gpp.json`, `opt_gap_3gpp.csv`; `REF_ROUNDS=30` | frozen | TRACEABLE (single-trajectory, no restarts) |
| Mean J v4 0.55126 / v5 0.57614 / ref 0.55259 | `opt_gap_3gpp.py` `mean_J` | `opt_gap_3gpp.json` | frozen | TRACEABLE |
| AERPAW n=136,987, bias +1.502 dB, RMSE 5.594 dB, LOS RMSE 5.646 dB | `validate_aerpaw.py::validate()` -> `main()` | `aerpaw_validation.json`, `aerpaw_validation_detail.json`; raw `f10..f13.csv` from Dryad 10.5061/dryad.2ngf1vj4r (17 GB, not shipped) | frozen | TRACEABLE (aggregate); raw source external |
| Multi-start J_final mean 0.547990, std(ddof1) 0.000931, solver_fail 150/600, monotone violations 2, conv(1e-3)=1.0 | `sim_analysis_3gpp.py --multistart` (`run_convergence_multistart`, `convergence_experiment`) | `convergence_multistart_summary.json/.csv` | `.venv_exp` re-run | TRACEABLE (separate verification run) |
| seed-0 re-run match: J_final 0.5471407226786077 vs pristine 0.5471407219285491, max_abs_diff 2.139e-9, within-1e-9 = false | same, `seed0_reference` | `.venv_exp/_scratch/original_trace.json` (reference, not shipped) | `.venv_exp` | TRACEABLE (recorded, not a hard assert) |
| Simulation parameter table | constants in `channel_3gpp.py`, `channel_38901_fading.py`; `sim_analysis_3gpp.py:115` `load_trace_demand()` | `channel_calib.json`, `fading_calib.json`, `azure_trace_demand.json` | frozen | TRACEABLE (source constants) |
| Azure demand: pre-clip 46 -> post-clip 40.95 Mb/s, 166/200 (83%) at bounds | `azure_trace_demand_gen.py`, `load_trace_demand()` | `azure_trace_demand.json` | source reachable at generation only | TRACEABLE (proxy, not measured traffic) |
| PL offset -1.7 dB applied to ULA-LOS only | `channel_3gpp.py:64` constant, `:139` `np.where(los_mask, pl_los + PL_CALIB_OFFSET_DB, pl_nlos)` | Mendeley CIR v2 10.17632/8p6r8ft4fz.2 (raw in `data_raw/`, gitignored) | frozen | TRACEABLE |
| Delay spread 104 ns from RMS ratio 0.327102 x measured median 33.9 ns | `channel_38901_fading.py:61` `ULA_LOS_DELAY_SPREAD_S=104e-9` | `fading_calib.json::delay_spread_calibration`; Mendeley CIR v2 | frozen | TRACEABLE |
| Rician K = 7 dB (model setting, deliberately lowered to match AERPAW large-scale; not a fitted value) | `channel_38901_fading.py:48,55`, `calibrate_official_fading.py`, manuscript | `calib_official.json` Table 7.8.3-1 | frozen | TRACEABLE (declared assumption) |
| Estimated K 11.244 dB (synthetic Rice moment estimate) | `make_fading_fig.py`, `channel_38901_fading.py::fading_statistics` | `fading_calib.json::fast_fading.estimated_k_dB_synthetic_series` | frozen | TRACEABLE (diagnostic only, NOT written back) |

## 2. Figure / table -> underlying machine-readable data

| Figure / table | Generator | Underlying data | Status |
|---|---|---|---|
| Fig. convergence | `sim_analysis_3gpp.py::convergence_experiment` | `convergence_multistart_traces.csv` (`seed=0` rows) / `summary.json::per_seed_traces["0"]`; multi-start re-run, not original figure bytes | PARTIAL |
| Fig. ablation / latency & ablation tables | `sim_analysis_3gpp.py::main` | `ablation.csv` | TRACEABLE |
| Fig. v2-v5 evolution | `make_evolution_fig()` :1258 / `make_v5_fig()` :1343 | same `run_variant()` calls; no separate per-step CSV | PARTIAL |
| Fig. gap / gap-bar | `opt_gap_3gpp.py::main` | `opt_gap_3gpp.csv`, `opt_gap_3gpp.json` | TRACEABLE |
| Fig. channel calibration | `make_channel_fig.py` | `channel_calib.json` | TRACEABLE |
| Fig. fading | `make_fading_fig.py` | `fading_calib.json`, `calib_official.json` (raw CDL source not shipped) | PARTIAL |
| Fig. AERPAW | `make_aerpaw_paper_fig.py` | `aerpaw_validation.json`, `aerpaw_validation_detail.json`; raw Dryad CSVs not shipped | PARTIAL |

## 3. Three-layer data attribution (Phase B)

- **L1 external measured raw:** AERPAW 10.5061/dryad.2ngf1vj4r; Mendeley CIR
  10.17632/8p6r8ft4fz.2 v2 (CC BY 4.0); Azure LLM Inference Trace 2024 (CC BY 4.0);
  self-collected UWB `.pkl` (not shipped). Raw material under `data_raw/` is gitignored and not
  redistributed.
- **L2 calibrated / derived parameters:** `channel_calib.json` (analytic-model-evaluation),
  `fading_calib.json` (simulated), `calib_official.json`, `mendeley_cir_calibration_input.json`,
  `azure_trace_demand.json`.
- **L3 simulation / aggregate results:** `ablation.csv`, `opt_gap_3gpp.*`,
  `convergence_multistart_*`, and the figures.

## 4. Calibration actions (Phase B, layered)

- **PL offset -1.7 dB** fitted from Mendeley CIR v2 and applied to the ULA-LOS branch only
  (`channel_3gpp.py:139`); the NLOS branch is unchanged. It improves Mendeley agreement but worsens
  AERPAW validation (bias -0.024 -> +1.502 dB, RMSE 5.392 -> 5.594). The two measurements imply
  about 1.7 dB different offsets; the Mendeley 10/15 m altitudes lie below the simulated 50-150 m.
  Both directions are disclosed.
- **Delay spread 104 ns** chosen so the generated PDP power-weighted RMS matches the measured
  33.9 ns median via the Monte-Carlo ratio 0.327102 (104 ~= 33.9 / 0.327102).
- **K not written back:** the Mendeley per-snapshot K remains diagnostic; the model keeps K = 7 dB.
  `estimated_k_dB_synthetic_series = 11.244` is a moment estimate over a synthetic Rice ensemble.
- **Azure demand proxy:** context-token shape from the Azure trace, mean-calibrated to 46 Mb/s and
  clipped to [30, 62]; the realised post-clip mean is 40.95 Mb/s with 166/200 cells at a bound.

## 5. Known limitations / author items

- Latency is single-machine wall clock; never claim a per-step hard guarantee.
- Open-field-to-urban extrapolation and the FM proxy are scope limitations.
- `convergence.png`'s original-run per-point bytes were never persisted; the seed-0 curve is
  recoverable from the multi-start CSV/JSON but its current values differ from the pristine single
  run by 2.139e-9 after the PL-offset change (recorded in `seed0_reference`, not a hard assertion).
- The `run_variant` path behind the gap numbers uses silent fallback; its solver-status spectrum is
  not separately persisted (UNVERIFIED). Multi-start counts solver failures explicitly (150/600).
- AUTHOR TODO: Zenodo DOI, repository URL, article DOI, ORCID, data licence confirmation,
  original-environment confirmation, `measured_tracks.json` source citation, and all manuscript TODO
  declarations.
