# Data and Code Availability — draft (ready to adapt into the manuscript)

> Status: this file records the availability statement for the IEEE TVT submission. The final
> manuscript's Declarations section is authoritative; this draft is kept in sync with the Phase B
> reproduction package. All `AUTHOR_TODO_…` placeholders are genuine author action items for the
> repository/deposit; **no DOI / URL / version is invented here**. Verified external identifiers:
> AERPAW Dryad 10.5061/dryad.2ngf1vj4r; Mendeley CIR v2 10.17632/8p6r8ft4fz.2; Azure trace GitHub
> `Azure/AzurePublicDataset` release `dataset-llm-2024`. Licences: code MIT, our curated data CC0-1.0,
> upstream data under their original licences.

---

## §1. English paragraph (ready to adapt)

```latex
\subsection*{Data and Code Availability}
The external data and the derived artefacts used in this work span three layers.
\textbf{Layer~1 (external measured raw data):} the AERPAW air-to-ground
path-loss measurements are available from Dryad
(doi:10.5061/dryad.2ngf1vj4r); the full $\sim$17\,GB raw package exceeds the
supplementary-file limits and the per-flight CSVs (``f10.csv''--``f13.csv'')
are read by the validation scripts through a \texttt{--csv-dir} argument.
The Mendeley aerial CIR data set v2
(doi:10.17632/8p6r8ft4fz.2, CC BY~4.0) supplies the measured impulse responses
used to fit the path-loss offset and the delay-spread scale. The demand proxy
is derived from the Microsoft Azure LLM Inference Trace 2024
(GitHub \texttt{Azure/AzurePublicDataset}, release \texttt{dataset-llm-2024},
CC BY~4.0; cite DynamoLLM, HPCA~2025, arXiv:2408.00741). A self-collected UWB
ranging data set supplies the mobility statistics; only its derived summary is
shipped. All Layer-1 raw material remains under its original licence and is
not redistributed here.

\textbf{Layer~2 (calibrated and derived parameters):} the calibrated model
inputs are released as machine-readable JSON files: \texttt{channel\_calib.json}
(analytic model evaluation), \texttt{fading\_calib.json} (simulated fading,
\texttt{data\_mode="simulated"}), \texttt{calib\_official.json},
\texttt{mendeley\_cir\_calibration\_input.json} and
\texttt{azure\_trace\_demand.json}. The path-loss offset ($-1.7$~dB) is applied
to the ULA-LOS branch only; the delay spread (104\,ns) is set so that the
simulated PDP RMS matches the measured 33.9\,ns median (Monte-Carlo ratio
0.327102); the Rician $K$ factor remains the declared 7\,dB model setting, with
the fitted per-snapshot $K$ retained only as a diagnostic (not written back).
The demand proxy is calibrated to a pre-clip target mean of 46\,Mb/s, giving a
realised post-clip mean of 40.95\,Mb/s with 166/200 cells at the clipping bounds.

\textbf{Layer~3 (simulation and aggregate results):} the authoritative
generator is \texttt{sim\_analysis\_3gpp.py}; \texttt{opt\_gap\_3gpp.py},
\texttt{make\_channel\_fig.py}, \texttt{make\_fading\_fig.py},
\texttt{calibrate\_official\_fading.py}, \texttt{validate\_aerpaw.py} and
\texttt{aerpaw\_validation\_detail.py} produce the optimality-gap, calibration
and measured-validation results. Aggregated results (\texttt{ablation.csv},
\texttt{opt\_gap\_3gpp.*}, \texttt{convergence\_multistart_*}) and the
\texttt{azure\_trace\_demand.json} / \texttt{mendeley\_cir\_calibration\_input.json}
inputs are supplied as Supplementary Data~S1 (CSV/JSON only), within the
50\,MB total / 30\,MB per-file limits. Prototype scripts (\texttt{sim\_analysis.py},
the \texttt{hrl\_airborne\_fm\_v1}--\texttt{v5} variants and \texttt{opt\_gap.py})
are retained for historical reference only. All code and Supplementary Data~S1
are archived in a public repository with a permanent Zenodo DOI:
repository \url{AUTHOR_TODO_REPOSITORY_URL}, archived release
doi:AUTHOR_TODO_ZENODO_DOI. Exact software versions are recorded in
\texttt{repro/requirements-frozen.txt}. The synthetic \texttt{--demo}
self-check writes only \texttt{*\_demo.*} files marked
\texttt{data\_mode="synthetic-demo"} and is not the measured validation.
Per-file provenance is in \texttt{repro/SUPPLEMENT\_MANIFEST.md} and the
numeric-to-script map in \texttt{repro/provenance.md}. The code is released
under MIT; our curated CSV/JSON data in Supplementary Data~S1, including the
UWB-derived mobility statistics, are CC0-1.0; upstream data remain under their
original licences (AERPAW Dryad, Mendeley CC BY~4.0, Azure CC BY~4.0).
```

---

## §2. Author notes / items needing a decision

1. **Route:** repository + Zenodo DOI plus Supplementary Data~S1. Remaining action: supply the
   repository URL and Zenodo DOI in the deposit and `CITATION.cff`.
2. **Placeholders (none may be fabricated):** `AUTHOR_TODO_REPOSITORY_URL`,
   `AUTHOR_TODO_ZENODO_DOI`, `AUTHOR_TODO_VERSION_STRING` (from `pip freeze` in the **original
   runnable environment**; a frozen record is in `repro/requirements-frozen.txt`), and the Data~S1
   numbering / in-repository paths. Licences are already decided (code MIT, our data CC0-1.0,
   upstream under original licences) and are written into `LICENSE` and `CITATION.cff`.
3. **Reported values:** sources of 20.41/248.91 ms, 12.2x/17.1x, -0.19%/+4.29%/+4.51%, and
   136,987/+1.502 dB/5.594 dB are in `repro/provenance.md`. Latency is single-machine wall clock
   and fluctuates; do not claim a per-step hard guarantee.
4. **Keep the verified DOIs:** AERPAW 10.5061/dryad.2ngf1vj4r, Mendeley 10.17632/8p6r8ft4fz.2 and
   the Azure trace reference are real and may be kept; a Zenodo DOI / repository / Data~S1 is
   required in addition.
5. **UWB mobility statistics:** derived `measured_tracks.json` ships under CC0-1.0 and the main
   simulation reads only that file; the external `.pkl` is needed only to re-run
   `extract_measured_tracks.py`. Its `summary.source` is still a bare path, so a source citation is
   an `AUTHOR TODO`.
6. **Convergence data:** the original `convergence.png` per-point bytes were never persisted; the
   seed-0 curve is recoverable from `convergence_multistart_traces.csv` / `per_seed_traces["0"]`.
   The multi-start products are a separate verification run, disclose 150/600 solver failures, and
   are not the figure's original bytes; use "subsequent multi-start verification" wording.
7. **Per-flight AERPAW CSVs:** ~20 MB each and technically includable, but under the upstream Dryad
   licence and not copied here; if included, state the subset and licence explicitly.
8. **Version-string source:** must come from the original runnable environment that generated the
   submission figures (with cvxpy installed); do not use a later re-run environment's versions.
