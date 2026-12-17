# Real-Time Joint Communication--Compute Scheduling for Split Foundation-Model Inference in UAV-Vehicular Aerial Networks

> **Authoritative reproduction entry point: [`repro/README.md`](repro/README.md).**
> This top-level README is a short orientation page. The complete, authoritative
> reproduction instructions, script-to-figure/table map, data provenance, caveats
> and author action items live in [`repro/README.md`](repro/README.md) and
> [`repro/provenance.md`](repro/provenance.md). If any statement here conflicts
> with those files, the files under `repro/` take precedence.

---

## 1. Title

- **Project / archive:** Simulation code and machine-readable results accompanying the manuscript
  *"Real-Time Joint Communication--Compute Scheduling for Split Foundation-Model Inference in
  UAV-Vehicular Aerial Networks"*, submitted to **Ad Hoc Networks**.
- **Canonical citation metadata:** [`repro/CITATION.cff`](repro/CITATION.cff).
- **Repository URL, archived release DOI and article DOI:** to be supplied by the authors before
  deposit (marked `AUTHOR TODO` in [`repro/CITATION.cff`](repro/CITATION.cff) and
  [`repro/data_availability_draft.md`](repro/data_availability_draft.md)).

## 2. Description

This repository contains the code, datasets and provenance needed to reproduce the results reported
in the manuscript. The study addresses real-time scheduling of a foundation-model (FM) inference
service carried by UAV-borne edge platforms: a joint optimizer selects transmit power, bandwidth,
UAV 3-D position, model-split point, quantization bits and early-exit flags under latency, accuracy
and feasibility constraints.

The reported pipeline is an accelerated successive-convex-approximation / block-coordinate-descent
(SCA–BCD) scheduler with model predictive control (MPC), DPP-compliant pre-built linearizations,
closed-form bandwidth and inference-control (split / quantization / early-exit) updates, and
CLARABEL cone programs for transmit power and UAV position. It is evaluated under the 3GPP TR 38.901
aerial channel model driven by measured ground-vehicle UWB mobility statistics, and validated against
a public AERPAW air-to-ground path-loss data set.

A key scope note (see [§4](#4-code-information)): only `sim_analysis_3gpp.py` and the helper scripts
listed in [`repro/README.md`](repro/README.md) constitute the manuscript pipeline. The five
`hrl_airborne_fm_v1.py` … `v5.py` prototypes, `sim_analysis.py` and `opt_gap.py` are **HISTORICAL
toy prototypes retained for reference only**; they are not part of the reported results and must not
be cited as such.

## 3. Dataset Information

- **External measured data (large-scale channel validation):** the AERPAW air-to-ground path-loss
  measurements are publicly available from Dryad,
  **doi:[10.5061/dryad.2ngf1vj4r](https://doi.org/10.5061/dryad.2ngf1vj4r)**. The full ~17 GB raw
  package is not redistributed here; the processed per-flight CSVs (`f10.csv` … `f13.csv`) are read
  by the validation scripts through a `--csv-dir` argument. See
  [`aerpaw_data/README.md`](aerpaw_data/README.md).
- **Included machine-readable results (Supplementary Data S1):** the aggregated CSV/JSON inputs and
  results behind every figure and table are under [`repro/supplement/`](repro/supplement/), with a
  per-file provenance manifest in [`repro/SUPPLEMENT_MANIFEST.md`](repro/SUPPLEMENT_MANIFEST.md) and a
  numeric-value-to-script map in [`repro/provenance.md`](repro/provenance.md). All files are CSV or
  JSON, within the supplementary limits of **≤ 50 MB total and ≤ 30 MB per file** (the assembled
  `paper/Data_S1.zip` is kept ≤ 30 MB).
- **Synthetic vs. measured:** `validate_aerpaw.py --demo` produces a **SYNTHETIC self-consistency
  demonstration** whose numbers must never be confused with the real AERPAW validation. Demo outputs
  are written to separately named `*_demo.*` files and are labelled
  `data_mode="synthetic-demo"`.
- **UWB mobility input:** the derived `measured_tracks.json` is supplied with the archive and is the
  only mobility input the main simulation reads; the raw external UWB source is required only to re-run
  the extraction script.

## 4. Code Information

- **Authoritative generator:** `sim_analysis_3gpp.py` (3GPP TR 38.901 channel + measured UWB
  mobility profile) produces the manuscript's convergence, ablation and evolution figures and the
  latency table. Additional authoritative helpers are `channel_3gpp.py`, `channel_38901_fading.py`,
  `opt_gap_3gpp.py`, `validate_aerpaw.py`, `aerpaw_validation_detail.py`, `make_channel_fig.py`,
  `make_fading_fig.py` and `make_aerpaw_paper_fig.py` (full list and exact commands in
  [`repro/README.md`](repro/README.md)).
- **Archival:** the `.py` source is archived through the repository plus a Zenodo DOI (see
  [`repro/data_availability_draft.md`](repro/data_availability_draft.md)); source code is not
  duplicated inside `repro/supplement/`, which holds only CSV/JSON inputs and aggregated results.
- **HISTORICAL prototypes (not the pipeline):** `hrl_airborne_fm_v1.py` … `v5.py`, `sim_analysis.py`
  and `opt_gap.py`, together with the root-level `mpc_evolution.png`, `v3_evolution.png`,
  `v4_evolution.png` and `v5_warmstart.png` figures. These toy prototypes were run only on an
  idealized free-space channel and are retained for background only. A previous version of this
  top-level README described them as the main method; that description is obsolete and has been
  superseded by [`repro/README.md`](repro/README.md).

## 5. Usage Instructions

All commands are run from the repository root (`airborne_fm_sim/`). For the complete command table,
including auxiliary-figure scripts and the multi-start option, see
[`repro/README.md`](repro/README.md).

```bash
# Authoritative main generator (3GPP channel + measured mobility)
python sim_analysis_3gpp.py

# Subsequent multi-start convergence verification (5 seeds x 40 rounds)
python sim_analysis_3gpp.py --multistart --seeds 0 1 2 3 4 --rounds 40

# Optimality-gap decomposition
python opt_gap_3gpp.py

# Real measured AERPAW validation (requires the Dryad CSVs)
python validate_aerpaw.py --csv-dir <AERPAW_csv_directory>

# SYNTHETIC self-check demo (NOT measured data)
python validate_aerpaw.py --demo
```

## 6. Requirements

The author-confirmed software environment (matching [`repro/requirements-frozen.txt`](repro/requirements-frozen.txt))
is: **Python 3.13.14, CVXPY 1.9.2, CLARABEL 0.11.1, NumPy 2.5.2, SciPy 1.18.0, Matplotlib 3.11.1**.
CLARABEL is the conic solver used by the authoritative scripts. Latency is single-machine
wall-clock (`time.perf_counter()`) and fluctuates run to run; objective J is deterministic.
A minimal install is:

```bash
pip install numpy scipy matplotlib cvxpy   # CLARABEL ships with CVXPY
```

See [`repro/README.md`](repro/README.md) §Requirements for the pinned-environment caveats, and
[`repro/requirements-frozen.txt`](repro/requirements-frozen.txt) / [`repro/environment.yml`](repro/environment.yml)
for the full dependency lists.

## 7. Methodology

The scheduler solves a joint communication–compute optimization in an MPC loop. Each step alternates
three blocks: (A) transmit power via CLARABEL, (B) bandwidth and split/quantization/early-exit
control via closed-form / quadratic-program updates that satisfy the rate, accuracy and discrete
constraints by construction, and (C) UAV 3-D position via CLARABEL on a conservative linearized
rate inner approximation. DPP-compliant pre-built problems with `cp.Parameter` placeholders and
CLARABEL warm-start are used to meet the real-time budget. Optimality-gap decomposition, channel
calibration and the AERPAW path-loss validation are produced by the helper scripts. Full details are
in the manuscript and in [`repro/provenance.md`](repro/provenance.md).

## 8. Citations

If you use this code or data, cite the manuscript and the archived release. Machine-readable
citation metadata (title, authors, year, article DOI and release DOI placeholders) is provided in
[`repro/CITATION.cff`](repro/CITATION.cff); fill the `AUTHOR TODO` fields before deposit.

- Underlying article: Wang Qinmin, Wang Zixin, Han Liang, Pei Fenggui, and Chen Chuxiang.
  *"Real-Time Joint Communication--Compute Scheduling for Split Foundation-Model
  Inference in UAV-Vehicular Aerial Networks,"* **Ad Hoc Networks**
  (year and DOI: `AUTHOR TODO`).
- Measured data sets: AERPAW A2G path loss, Dryad doi:[10.5061/dryad.2ngf1vj4r](https://doi.org/10.5061/dryad.2ngf1vj4r);
  Mendeley CIR v2 doi:[10.17632/8p6r8ft4fz.2](https://doi.org/10.17632/8p6r8ft4fz.2) (CC BY 4.0);
  Azure LLM Inference Trace 2024 (CC BY 4.0, GitHub `Azure/AzurePublicDataset`; cite DynamoLLM,
  HPCA 2025, arXiv:2408.00741).
- Software dependencies (CVXPY, CLARABEL and related work) are cited in the manuscript bibliography
  (`paper/manuscript_ieee_tvt.tex`).

## 9. License & Contribution Guidelines

- **Licence:** the **code** (`.py` source) is released under the **MIT licence**; the **data** — all
  CSV/JSON in [`repro/supplement/`](repro/supplement/), including the self-collected UWB-derived
  `measured_tracks.json` — are released under **CC0-1.0**. See [`repro/LICENSE`](repro/LICENSE).
- **Contributions:** the reproduction package is curated by the authors; machine-readable results
  under [`repro/supplement/`](repro/supplement/) are curated snapshots — do not edit them directly.
  Issues and corrections may be reported through the repository's issue tracker. Author
  contributions, competing interests, ethics and funding statements are declared in the manuscript
  (`paper/manuscript_ieee_tvt.tex`) and remain author action items.
- **Data reuse:** the upstream AERPAW measured data set remains governed by its **original licence at
  the Dryad deposit** (doi:[10.5061/dryad.2ngf1vj4r](https://doi.org/10.5061/dryad.2ngf1vj4r));
  the raw per-flight CSVs are not redistributed here. The derived UWB data shipped in the repository
  are CC0-1.0, but their `summary.source` still needs a source citation (`AUTHOR TODO`).

> **Author action items before submission** (Zenodo DOI, repository URL, article DOI/year, ORCID,
> exact-version reconciliation, source attribution for the UWB-derived data, and the manuscript
> declaration placeholders) are
> consolidated in [`repro/README.md`](repro/README.md) §"Author action items" and in
> [`repro/data_availability_draft.md`](repro/data_availability_draft.md).
