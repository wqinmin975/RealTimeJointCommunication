# Provenance map — manuscript values / figures → script + function + input + environment + commit

Corresponds to the PeerJ Computer Science **resubmitted** manuscript `paper/manuscript_peerj.tex`
(read-only cross-check; not modified). Figure/table numbers are taken from that file's `\label{}`;
line numbers are its current line numbers (they will drift if the authors revise the manuscript —
locate by label).

> **Manuscript-version uniqueness:** every `manuscript_peerj.tex:NNN` reference in this table means
> the **PeerJ CS resubmission**. The repository also holds two older drafts,
> `paper/manuscript_access.tex` (IEEE Access) and `paper/manuscript.tex`; the same statements have
> **different line numbers** in them — e.g. "6 tracks / 1992 rounds / 0.055 m" is at
> `manuscript_access.tex:863–864`, `manuscript_peerj.tex:786–787`, `manuscript.tex:662–663`;
> "multi-start remain future work" is at `manuscript_access.tex:703`, `manuscript_peerj.tex:626`,
> `manuscript.tex:558`. **Never mix line numbers across the three manuscripts**; always use the
> resubmission `manuscript_peerj.tex`.

## Legend and global premises

- **Status:** `TRACEABLE` = traceable to a specific script/function/data file; `PARTIAL` = partially
  traceable; `UNVERIFIED` = cannot be traced / not confirmed, **must not be cited as an established
  fact**.
- **commit column:** this repository is currently **not a git repository** (verified: `git rev-parse`
  fails), so all entries are `N/A (no git repo)`. `AUTHOR TODO`: fill in the release tag / commit hash
  after archiving to Zenodo/GitHub.
- **environment column:** the exact Python / CVXPY / CLARABEL / OS versions of the run that generated
  the submission figures (mtime batch **2026-10-07 08:42–08:44**) were **not recorded → UNVERIFIED /
  `AUTHOR TODO`**. exp-worker's multi-start verification on **2026-11-12** in the isolated virtual
  environment `.venv_exp` is **a separate re-run** (its exact versions are recorded in that product's
  JSON `environment` / `software` blocks) and **must not be treated as the original submission
  environment or as a version pin**. Versions measured on this machine (the typesetting machine) are
  likewise not the original run environment (and cvxpy/CLARABEL are absent), and **must not be written
  into any deliverable as a pin**. A full frozen-environment record is in `repro/requirements-frozen.txt`.
  `AUTHOR TODO`: the authors should run `pip freeze` in the **original runnable environment** and fill
  this in.
- **Two independent timing runs:** see §A; **`ablation.csv` provenance caveat:** see §B;
  **demo vs. measured isolation:** see §C; **multi-start products are not the original figure bytes /
  solver-failure disclosure:** see §D; **UWB provenance and counts:** see §E.

### ⚠ Line-number basis / drift note (read first)

All `:NNN` line numbers in this table follow the **repro-audit and task-background 2026-10-07 snapshot**
(when `sim_analysis_3gpp.py` had 959 lines). **On 2026-11-12 exp-worker restructured that script for the
multi-start verification (959 → 1423 lines), shifting line numbers downward**: therefore **locate by
function name**; line numbers are auxiliary only. `validate_aerpaw.py` / `aerpaw_validation_detail.py`
also shifted from this reproduction-package work. `opt_gap_3gpp.py` is **unchanged**, so its
`:87/89/95/96/99/113/117/138` remain exact.

| Locator | 2026-10-07 snapshot | 2026-11-12 current | Note |
|---------|---------------------|--------------------|------|
| system-parameter constants | `sim_analysis_3gpp.py:44–101` | `:49–106` | content unchanged, shifted down 5 lines |
| `solve_unaccel()` | `:257` | `:262` | exp-worker added `solve_stats=None` |
| `run_variant()` | `:490` | `:514` | — |
| `convergence_experiment()` | `:643–688` | `:795–` | signature changed to `seed=0, rounds=40, out_png=None, dump=True, users=None` (`users` shares the scenario across 5 seeds, guaranteeing bit-identical seed 0) |
| `main()` | `:838` | `:1283` | — |
| `run_variant()` call in `main()` | `:878` | `:1322` (loop), `:1323` | — |
| `rel_lat` computation | `:882–884` | `:1327–1329` | — |
| `ablation.csv` write | `:892` | `:1337` | — |
| 50 ms `ax.axhline` | `:916` | `:1361` (also `:1245` in the evolution figure) | — |
| `ablation.png` save | `:938` | `:1383` | — |
| `frac50=(dec_ms<50.0)` | `:620` | `:644` (inside `run_variant()`) | — |
| `validate()` | `validate_aerpaw.py:99` | `validate_aerpaw.py:113` | — |
| JSON write | `validate_aerpaw.py:214` | `validate_aerpaw.py:276` | changed to `_json_safe` + `allow_nan=False` |
| `main()` | `aerpaw_validation_detail.py:44` | `:49` | added `--csv-dir` |
| `ALL` summary / JSON write | `:85` / `:143` | `:105` / `:163` | — |

---

## §A. Two independent timing runs (mandatory caveat, author ruling needed)

| Data file | Timing values | `run_variant` call that produced them | Cited by the manuscript as timing? |
|-----------|---------------|---------------------------------------|------------------------------------|
| `ablation.csv` | v5 **13.3 ms**, v4 **227 ms**, v4 `rel_lat_x` **17.1×** | `sim_analysis_3gpp.py:878` (5-variant loop in `main()` → `:892` writes CSV) | **Yes** (abstract, tab:abl, tab:lat) |
| `opt_gap_3gpp.json` | `mean_lat_ms.v4 = 225.7240400009323`, `v5 = 14.610509999329224` | `opt_gap_3gpp.py:87` (`lat_ms[name] = m["mean_lat"]`, L89) | **No** |

- These are **two independent runs / two independent processes** (two independent `run_variant` call
  groups, different CLARABEL canonicalization / DPP-cache / warm-start state), i.e. **between-run timing
  variation**; **NOT a data conflict, NOT two revisions of one measurement**.
- The two speed-up ratios differ: 227/13.3 ≈ **17.07×** vs 225.724/14.6105 ≈ **15.45×**
  (`opt_gap_3gpp.py:113` prints the latter).
- The objective `J` is determined by fixed seeds and is identical across the runs
  (v4 ≈ 0.6101066, v5 ≈ 0.7322259, ref ≈ 0.6096518); latency is wall-clock and varies by machine and
  run, so it is **not comparable across runs**.
- **Whole-project grep evidence:** `225.724` / `14.6105` appear only at `opt_gap_3gpp.json:12–13`,
  with **zero references in any `.tex`** → **the manuscript's 227 / 13.3 / 17× need no change**.
- **Requirement: do not mix, do not treat as revisions; do not silently unify / average / swap;
  DO NOT change manuscript numbers.** `AUTHOR TODO`: state explicitly which set the manuscript uses and
  explain the timing basis in Methods and Data Availability; `opt_gap_3gpp.json` already has a `note`
  field — consider documenting the timing source there or in the supplement so reviewers do not
  question the manuscript values when comparing with the supplement package.

## §B. `ablation.csv` provenance caveat (do not assert confirmed)

- **High confidence by content:** the `ablation.csv` v5 row (13.3 / 14.4 / 100 / 0.761 / 0.732) and v4
  row (227 / 311 / 0 / 0.762 / 0.610) match `manuscript_peerj.tex:834–835` (tab:abl) item by item, so
  it can be judged a 3GPP-version content.
- **But generation process/time unconfirmed:** mtime **2026-10-07 08:44:45.886414**, about 97 seconds
  later than the 08:43 evolution-figure batch (`paper/figs/ablation.png` 08:43:08.377358, etc.); the
  CSV-writing code point `sim_analysis_3gpp.py:892` executes **before** the `ablation.png` `savefig`
  (`:938`); `sim_analysis.py` (HISTORICAL prototype) and `sim_analysis_3gpp.py` write **byte-identical
  12-column CSV headers**; and there is **no run log**.
- **Unified wording (use verbatim):** **"high confidence 3GPP version by content; generating
  process/time unverified"**. **Do not claim** it was confirmed to be produced by a specific run of
  `sim_analysis_3gpp.py`, and do not upgrade "content matches" into "generation process confirmed".
- By contrast, `paper/figs/convergence.png` provenance is **reliable** — mtime 08:42:47 falls between
  `sim_analysis_3gpp.py` (08:42:32) and the evolution-figure batch (08:43:08–08:43:14), and those
  evolution figures are generated **only** by `sim_analysis_3gpp.py::main()`.

## §C. demo vs. measured isolation

- Real measured: `aerpaw_validation.json` (`data_mode="measured"`, `is_real_measurement=true`,
  `source="f10.csv; f11.csv; f12.csv; f13.csv"`).
- SYNTHETIC demo: `aerpaw_validation_demo.*` (`data_mode="synthetic-demo"`,
  `is_real_measurement=false`, with `notice`). On this machine the demo output is n=2000 / RMSE 5.51 dB /
  bias −0.10 dB — **completely unrelated to 136,987 / −0.02 dB / 5.4 dB and must not be cited**.
- `aerpaw_validation.json`'s `rmse_nlos_db` was originally a bare `NaN`; changed to JSON `null`
  (because `frac_model_los=1.0`, no NLOS subset, RMSE undefined); strict `json.loads` passes.

## §D. Multi-start products (a separate re-run, not the original figure bytes)

- `paper/data/convergence_multistart_traces.csv` (columns `seed,block_index,J`, **800 data rows =
  5 seed × 160 blocks**, contiguous block_index 1..160 per seed) and
  `paper/data/convergence_multistart_summary.json` (containing `per_seed` / `per_seed_traces` /
  `aggregate` / `definitions` / `software` / `environment` / `command` / `utc_timestamp` /
  `seed0_reference` / `figure_integrity`) were **really generated and written to disk** by exp-worker
  on 2026-11-12 in the isolated virtual environment `.venv_exp` (cvxpy installed successfully there,
  `installed_solvers()` includes CLARABEL; **not** the 2026-10-07 original submission-figure run).
  **These products are strictly validated and really exist — not UNVERIFIED / pending**; they are
  nevertheless **another re-run** and must not be treated as the original submission environment or
  the original figure bytes.
- **Machine-readable underlying data for `convergence.png` (authoritative wording):** the original run
  (2026-10-07) only plotted the figure and did not write per-block traces to disk; **however the
  complete 160-point J sequence for the single trajectory (seed=0) is now recoverable**, at: all 160
  `seed=0` rows of `convergence_multistart_traces.csv`, and `per_seed_traces["0"]` in `summary.json`.
  exp-worker independently re-ran the **unmodified original file** and verified seed-0 is **bit-identical**
  (`same_length=True`, `max|ΔJ|=0.0`, J from 0.8081407143280384 → 0.5471407219285491). Therefore the
  underlying data for fig:conv should be recorded as **"= seed 0 rows of the multi-seed CSV /
  `per_seed_traces['0']`"**, **not** as a separate `convergence.csv` existing. Note this is a
  **re-run reproduction**, not the original run's bytes.
- `summary.json` self-reports `figure_integrity.committed_figure_written_by_this_run=false`, i.e. the
  re-run did not overwrite `paper/figs/`; `ablation.csv` mtime remains 2026-10-07 08:44:45 and
  `paper/figs/*` are untouched. Refer to these as a "subsequent multi-start convergence verification".
- **Solver-failure disclosure (verified by exp-worker):** 5 seed × 120 calls = **148 failures in 600
  solver calls (24.7%)** (29–31 per seed), **100% concentrated in the UAV-position feasibility block**
  (CLARABEL SolverError / infeasible / infeasible_inaccurate / user_limit), with the UAV position not
  updated on failure; a further **22 `optimal_inaccurate` cases were treated as success** by the
  original code. These are exactly what `try/except Exception: pass` silently swallowed. Counts are in
  `summary.json`'s `aggregate.solver_failures_total / solver_calls_total` and
  `per_seed[].solver_failures_total / solver_exceptions / solver_nonoptimal / solver_calls`; the
  per-block breakdown script is `.venv_exp/_scratch/diagnose_fallbacks_per_block.py`.
  **Therefore this package makes no "clean / monotone convergence" claim**; the manuscript
  `manuscript_peerj.tex:623–626` "the curve is monotone …" and `:626 / :1137–1138 / :1293–1294`
  "multi-start statistics remain future work" conflict with the completed 5-seed verification and
  **must be updated by the lead** (this package does not edit the manuscript).
- **0.06% / 21.7% are single-trajectory:** `opt_gap_3gpp.py`'s `REF_ROUNDS=30` gives each variant
  **one run, no restarts**; these two gap numbers **must not be described as multi-start support**.
  Moreover the `run_variant` path also has silent fallback and solver status not written separately →
  the solver success/failure spectrum of **that path (not the multi-start verification)** is
  **UNVERIFIED / `AUTHOR TODO`**.
- **Non-existent "phantom artifacts" (do not look for them or list them as pending):**
  `convergence.csv`, `solver_status.csv`, `solver_events.csv` and the `SOLVER_EVENTS` symbol **do not
  exist anywhere in the project**; repro-exec stopped work after finding exp-worker concurrently
  editing the same function, and did not implement them. **The equivalents are the already-written
  `paper/data/convergence_multistart_*`**: trace persistence is covered by
  `convergence_multistart_traces.csv`, and CLARABEL-fallback visibility is covered by exp-worker's
  `solve_stats` instrumentation counting per-seed failures into `summary.json`. This package does not
  reference these phantom files, nor describe "edited" as "reproduced".
- **Function-name freeze (confirmed by exp-worker; stable when located by function name):**
  `paper/data/` is finalised and no longer edited.
  - changed: `solve_unaccel` (+`solve_stats`), `convergence_experiment`
    (+`seed/rounds/out_png/dump/users`), `main()` (**itself unchanged**, only line numbers shifted;
    `__main__` gained an argparse branch).
  - added: `_ORIGINAL_UAVS0` (constant), `_poor_init`, `_plot_convergence`, `_agg`,
    `_trace_metrics`, `_write_summary_md`, `run_convergence_multistart`.
  - unchanged: `run_variant`, `FastSCASolver`, `solve_lqe_analytic`, `make_evolution_fig`,
    `make_v5_fig`, `make_users`, `channel_gains`, etc.
  - only possible later change: if the lead asks to write the per-block breakdown of "all 148 failures
    in the position block" into JSON/md, exp-worker will re-run (changing hashes and UTC) and
    **notify this package first to resynchronise the copies**; until then the two `repro/supplement/`
    copies are finalised.

## §E. UWB mobility statistics: obstacle downgraded, provenance and count cross-check

- **Not a runtime obstacle:** `sim_analysis_3gpp.py::load_measured_speed_profile()` (`:194–231`)
  **reads only the in-repo `measured_tracks.json`** (203,363 B, shipped in `supplement/`), with a
  constant-speed fallback at `:196–199`; **the main simulation does not read `E:\data`**. Wording:
  *derived speed statistics ship with the repository; `E:\data` is needed only to re-run the extraction
  script* (the offline extraction stage of `extract_measured_tracks.py:20`). `aerpaw_data/` contains only
  `README.md`, so the missing 17 GB raw package is a real gap, but unrelated to the UWB mobility
  statistics.
- **Count cross-check (`AUTHOR TODO`, not silently reconciled):** an audit note said the "shipped JSON
  has 4 tracks / 1195 rows, inconsistent with the manuscript's 6 tracks". **Verified: the JSON has
  12,134 lines / 203,363 B, `summary.n_tracks=6`, `n_rounds_total=1992`,
  `ranging_error.*.err_median_m=0.055`, and `tracks` has 6 keys** (`eee_01/02/03 × tag200/201`),
  matching `manuscript_peerj.tex:786–787` (and `manuscript_access.tex:863–864`) "6 tracks, 1992 ranging
  rounds, 0.055 m median" item by item; no 4-tracks / 1195-rows product exists anywhere in the project
  → **there is no 4-vs-6 inconsistency**. If the audit saw another version / partial view, the authors
  should re-check; if the lead removes these counts from the new scope text, state the reason (the
  measured data are 6 tracks).
- **Licence / provenance:** the derived `measured_tracks.json` ships in `repro/supplement/` under
  **CC0-1.0**; its `summary.source` is still a bare path
  `E:\data\eee_{01,02,03} (UWB ranging, 3 fixed anchors @ z=1.5 m)` with **no DOI / citation
  declaration** — a source attribution is an `AUTHOR TODO`. The raw `E:\data` source is not shipped,
  so its redistribution remains to be confirmed.

---

## 1. Quantitative-claim mapping table

| Manuscript item / location | Claim | Script | Function / line | Input data | Environment | commit | Status |
|----------------------------|-------|--------|-----------------|------------|-------------|--------|--------|
| abstract L40–41, L300 | 136,987 measured path-loss samples; bias −0.02 dB; RMSE 5.4 dB (exact 5.39) | `validate_aerpaw.py` + `aerpaw_validation_detail.py` | `validate()` :99–128; `main()` :85–92 (ALL) | `aerpaw_validation.json`, `aerpaw_validation_detail.json`; raw `f10..f13.csv` (Dryad `10.5061/dryad.2ngf1vj4r`, 17 GB, **not shipped**) | original batch versions UNVERIFIED | N/A (no git repo) | **TRACEABLE** (aggregate values); raw 17 GB source UNVERIFIED |
| abstract L43, L97; tab:abl L835; tab:lat L986 | v4 mean **227 ms** (p95 311 ms, 0% <50 ms) | `sim_analysis_3gpp.py` | `main()` → `run_variant()` :878 → CSV :892/899 | `ablation.csv` row `v4`; `measured_tracks.json` (speed profile) | UNVERIFIED / `AUTHOR TODO` | N/A | **PARTIAL** (value traceable; but see caveats §A/§B) |
| abstract L50; tab:abl L834; tab:lat L986; L598, L137 | v5 mean **13.3 ms** (p95 14.4 ms, 100% <50 ms) | `sim_analysis_3gpp.py` | same | `ablation.csv` row `v5` | UNVERIFIED | N/A | **PARTIAL** (same) |
| abstract L51; L851; L996; L1250 | **17× / 17-fold** speed-up | `sim_analysis_3gpp.py` | `main()` :882–884 (`rel_lat = mean_lat/lat_ref`) → CSV column `rel_lat_x` | `ablation.csv` (v4=17.1) | UNVERIFIED | N/A | **PARTIAL** (227/13.3≈17.1; see §A: another independent run gives 15.45×) |
| abstract L43, L50; multiple | **50 ms** hard real-time budget | `sim_analysis_3gpp.py` | `run_variant()` :620 (`frac50=(dec_ms<50.0).mean()`); `main()` :916 (`ax.axhline(50)`) | none (**design constraint, literal 50.0**, not a measurement) | N/A | N/A | **TRACEABLE** (design constant) |
| abstract L53; L358; L1037; tab:gap L1066; L1109 | convexification gap **0.06%** (v4 vs 30-round ref mean, max 0.22%) | `opt_gap_3gpp.py` | `gap_pct()` :59; :96 `g_v4`; :99 `s_v4=stat(...)` → :138 JSON | `opt_gap_3gpp.json: surrogate_gap_v4_pct.{mean=0.0620603, maxabs=0.2233844}`; `opt_gap_3gpp.csv` column `gap_v4_pct` | UNVERIFIED | N/A | **TRACEABLE** |
| L143, L872, L1038; tab:gap L1067; L1106, L1114, L1283 | acceleration cost **+21.7%** (mean, max 67.4%) | `opt_gap_3gpp.py` | :95 `g_acc=gap_pct(J["v5"],J["v4"])`; :99 `s_acc=stat(...)`; :97/99 `s_v5` → JSON | `opt_gap_3gpp.json: acceleration_cost_pct.mean=21.6637` (and `surrogate_gap_v5_pct.mean=21.7322`); `opt_gap_3gpp.csv` column `acc_gap_v5_v4_pct` | UNVERIFIED | N/A | **TRACEABLE**; note the manuscript uses one "21.7%" for two slightly different quantities (21.66% and 21.73%); tab:gap note L1071 says per-drift mean |
| tab:gap L1066–1068 | Mean J: v4 0.610 / v5 0.732 / ref 0.610 | `opt_gap_3gpp.py` | :88 `J[name]=m["Js"]`; :130 `mean_J` | `opt_gap_3gpp.json: mean_J` | UNVERIFIED | N/A | **TRACEABLE** |
| tab:params L647–676; body L678–703 | simulation parameter table (see §3) | `sim_analysis_3gpp.py` + `channel_3gpp.py` + `channel_38901_fading.py` | constants :44–101 / :47–53 / :65–72 | `channel_calib.json`, `fading_calib.json` | UNVERIFIED | N/A | **TRACEABLE** (source constants) |
| fig:conv caption L632 | SCA–BCD convergence curve | `sim_analysis_3gpp.py` | `convergence_experiment()` :643–688 → `paper/figs/convergence.png` | original run's per-point bytes never written (UNVERIFIED); **but the single-trajectory curve is fully recoverable from §D's `convergence_multistart_traces.csv` `seed=0` all 160 rows / `per_seed_traces["0"]`** (independent re-run of the unmodified file verified bit-for-bit `max\|ΔJ\|=0.0`), a re-run reproduction, not original bytes; **no separate `convergence.csv`** | re-run environment see §D (not original) | N/A | **PARTIAL→recoverable** (figure traceable; underlying curve recovered by re-run, see §D) |
| body L295 (CV≈0.06), fig:fading L321–322 | fast-fading / shadowing calibration | `make_fading_fig.py` + `calibrate_official_fading.py` | `main()`; `calibrate_official_fading.py:205` | `fading_calib.json`, `calib_official.json`; the latter's raw source `D:/matlab_work/cdl_data.json` **not shipped / UNVERIFIED** | UNVERIFIED | N/A | **PARTIAL** (derived JSON shipped; raw source UNVERIFIED) |

> **Qualifier on the two gap numbers in the table:** 0.06% and 21.7% both come from
> `opt_gap_3gpp.py` with `REF_ROUNDS=30`, **one run per variant, no restarts** → **single-trajectory**,
> **must not be described as multi-start support**; that `run_variant` path also has silent fallback
> and no solver-status persistence → its success/failure spectrum is UNVERIFIED (see §D).
> **UWB mobility statistics** (`measured_tracks.json`) provenance, non-runtime-obstacle status and
> 6-tracks cross-check are in §E; **manuscript version / line-number uniqueness** is in the preamble;
> **two timing runs** in §A, **`ablation.csv`** in §B.

## 2. Figure/table mapping table

| Manuscript figure / table | File | Generating script | Function / line | Underlying machine-readable data | Status |
|---------------------------|------|-------------------|-----------------|----------------------------------|--------|
| fig:conv (L631) | `paper/figs/convergence.png` | `sim_analysis_3gpp.py` | `convergence_experiment()` :643–683 | **= seed 0 all 160 rows / `per_seed_traces["0"]` of the multi-seed CSV** (`paper/data/convergence_multistart_traces.csv` + `..._summary.json`; bit-identical re-run verification, re-run reproduction not original bytes, see §D); **no separate `convergence.csv`** | PARTIAL→recoverable |
| fig:ablation (L889) | `paper/figs/ablation.png` | `sim_analysis_3gpp.py` | `main()` :906–938 | `ablation.csv` (§B caveat) | PARTIAL |
| tab:abl (L828) / tab:lat (L981) / tab:v4ev (L959) | — | `sim_analysis_3gpp.py` | `main()` :892 CSV; `:617–637` `run_variant()` metrics | `ablation.csv` | PARTIAL |
| fig:v2 (L928) | `paper/figs/mpc_evolution.png` | `sim_analysis_3gpp.py` | `make_evolution_fig()` :705 / `main()` :946–955 | `ablation.csv` co-sourced `run_variant()` trajectories (not separately persisted → UNVERIFIED) | PARTIAL |
| fig:v3 (L935) | `paper/figs/v3_evolution.png` | same | same | same | PARTIAL |
| fig:v4 (L942) | `paper/figs/v4_evolution.png` | same | same | same | PARTIAL |
| fig:v5 (L948) | `paper/figs/v5_warmstart.png` | `sim_analysis_3gpp.py` | `make_v5_fig()` :790 / `main()` :950–955 | same | PARTIAL |
| fig:gap (L1085) / tab:gap (L1061) | `paper/figs/opt_gap.png`, `opt_gap_bar.png` | `opt_gap_3gpp.py` | `main()` :146–182 (figures), :116–139 (data) | `opt_gap_3gpp.csv` (per step), `opt_gap_3gpp.json` (aggregate) | **TRACEABLE** |
| fig:chcalib (L363) | `paper/figs/channel_calib.png` | `make_channel_fig.py` | `main()` :79 (figure), :126–127 (JSON) | `channel_calib.json` | **TRACEABLE** |
| fig:fading (L321) | `paper/figs/fading.png` | `make_fading_fig.py` | `main()` :77 (figure), :106–107 (JSON) | `fading_calib.json`, `calib_official.json` (raw source UNVERIFIED) | PARTIAL |
| fig:aerpaw (L746) | `paper/figs/aerpaw_measured.png` | `make_aerpaw_paper_fig.py` | `main()` :120 | `aerpaw_validation.json`, `aerpaw_validation_detail.json`; raw `f10..f13.csv` **not shipped / UNVERIFIED** | PARTIAL |
| (validation scatter + CDF, not a manuscript figure) | `aerpaw_validation.png` | `validate_aerpaw.py` | `main()` :273 | `aerpaw_validation.json` | **TRACEABLE** |
| (detail figure, not a manuscript figure) | `aerpaw_validation_detail.png` | `aerpaw_validation_detail.py` | `main()` :142 | `aerpaw_validation_detail.json` | **TRACEABLE** |

## 3. Simulation parameter table (tab:params), item by item

| Parameter | Manuscript value | Source location |
|-----------|------------------|-----------------|
| carrier `f_c` | 3.5 GHz | `channel_3gpp.py:48` `F_HZ=3.5e9`; `sim_analysis_3gpp.py:51` `F_CARRIER=ch3g.F_HZ` |
| antenna gains | 4 / 2 dBi | `channel_3gpp.py:49–50` |
| total bandwidth / per link | 10 MHz / 10/3 MHz | `channel_3gpp.py:52` `B_REF_HZ=10e6`; `sim_analysis_3gpp.py:60,101` |
| transmit power | [0.01, 1.0] W | `sim_analysis_3gpp.py:61–62` |
| UAV count / user count | 3 / 5 | `sim_analysis_3gpp.py:46–47` |
| area / altitude | 200×200 m / 50–150 m | `sim_analysis_3gpp.py:44–45` |
| shadowing σ / correlation distance | 4 dB / 37 m | `channel_38901_fading.py:65,69` |
| fast-fading K / clusters | 7 dB / 12 | `channel_38901_fading.py:55,72` |
| demand ramp | 30 → 62 Mb/s / 40 steps | `sim_analysis_3gpp.py:87–88`; `main()` :847–850 |
| MPC horizon / Δt / V_step | 3 / 0.1 s / 1.0 m | `sim_analysis_3gpp.py:70–73` |
| weights | W_lat=1.0, W_en=0.3, W_acc_base=2.0, μ=0.5 | `sim_analysis_3gpp.py:75–78` |
| FM proxy | L_FM={0.02,0.04,0.07,0.11,0.16}, A_FM={0.55,…,0.95} | `sim_analysis_3gpp.py:65–66` |
| early-exit / quantization penalty | 0.06 / 0.005 | `sim_analysis_3gpp.py:67–68` |
| accuracy floor A_min | 0.75 | `sim_analysis_3gpp.py:547` |
| outer-loop rounds | 3 / 5 / 10 (v5 / v4–v2 / v1) | `sim_analysis_3gpp.py:852–869` |
| random seeds | channel 2024 / fading 991 | `sim_analysis_3gpp.py:57–58` |
| `M=500` / `τ_OOD=0.7` | "not exercised" | manuscript L672–673 states these are unused → **UNVERIFIED / no corresponding source constant** (author-confirmed) |
| "rate ≈57–68 Mb/s" / "slack <0.02 Mb/s" | body L689–695 | derived from `channel_calib.json:achievable_rate_Mb_s`; per-step slack not persisted → **PARTIAL / UNVERIFIED** |

## 4. Items explicitly marked UNVERIFIED

1. Exact Python / CVXPY / CLARABEL / OS versions of the original submission batch (2026-10-07) — no record.
2. `ablation.csv` generation process / time (§B).
3. `convergence.png` **original-run** per-point bytes — never written to disk (UNVERIFIED). Note: the
   single-trajectory curve itself **is recoverable** in §D's `seed=0` 160 rows / `per_seed_traces["0"]`,
   verified bit-for-bit by re-running the unmodified file; "UNVERIFIED" here refers only to "the bytes
   of the original run", not to "curve data unavailable".
4. Per-step trajectories of the evolution figures fig:v2–v5 — in memory only, no separate CSV/JSON.
5. AERPAW 17 GB raw `f10..f13.csv` (exceeds supplementary limits; authors must download / archive).
6. `calib_official.json`'s raw source `D:/matlab_work/cdl_data.json`; `measured_tracks.json`'s raw
   source `E:\data` UWB `.pkl` — both external data, not shipped (but the UWB-derived speed statistics
   **are shipped**, see §E; the main simulation does not read `E:\data`, so this is **not a runtime
   obstacle**).
7. Zenodo DOI, GitHub repository URL, ORCID, copyright holder / year — all `AUTHOR TODO`. **Licences
   are already decided by the authors and are no longer UNVERIFIED: code = MIT, data in
   `repro/supplement/` (all CSV/JSON, including the self-collected UWB-derived statistics) = CC0-1.0,
   upstream AERPAW measured data = its original Dryad licence.**
8. `M=500` / `τ_OOD=0.7`, per-step rate slack — manuscript states unused or no persisted data.
9. Ruling on the two independent timing runs (§A).
10. `measured_tracks.json`'s `summary.source` has no DOI / citation declaration — the shipped derived
    JSON is CC0-1.0, but a source attribution is pending and redistribution of the raw UWB source is to
    be confirmed (§E).
11. Solver status / fallback spectrum of the `run_variant` path where the 0.06% / 21.7% gaps come from —
    not separately persisted (§D).
12. Ruling on the manuscript's monotone / "multi-start remain future work" statements versus the
    completed 5-seed verification — handled by the lead; this table does not edit the manuscript (§D).

---

## 5. `AUTHOR TODO` (items related to this table)

- Fill in commit / release tag, exact software versions (**run `pip freeze` in the original runnable
  environment; never use this machine's or a re-run environment's versions**), ORCID, affiliations,
  Zenodo DOI and repository URL. **Licence selection is already decided by the authors (code MIT,
  data CC0-1.0, upstream AERPAW under its original Dryad licence) and is synchronised in
  `repro/LICENSE` and `repro/CITATION.cff` by the lead.**
- Rule on the two timing sets in §A (do not mix / do not treat as revisions / do not change manuscript
  numbers); confirm the `ablation.csv` wording in §B. The single-trajectory curve's machine-readable
  underlying data in §D **is already on disk** (seed 0 rows / `per_seed_traces["0"]` of the multi-seed
  CSV, verified bit-for-bit by re-run), **no need to add it again**; the authors only need to confirm the
  "re-run reproduction" wording and state honestly that the original run's bytes are unavailable
  (§4, item 3).
- Download and archive the 17 GB AERPAW raw package; decide the Data S1 subset (the upstream data's
  original Dryad licence governs any per-flight CSV redistribution).
- Add a source DOI / citation to `measured_tracks.json`'s `source` (the shipped derived JSON is
  CC0-1.0; redistribution of the raw UWB source is to be confirmed); re-check the 6-track count in §E;
  if these counts are removed from the manuscript, state the reason.
- Lead to update the manuscript: align the monotone / future-work statements with the 5-seed
  verification and the 24.7% solver-failure disclosure; label 0.06% / 21.7% as single-trajectory.
