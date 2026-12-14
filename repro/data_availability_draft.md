# Data and Code Availability — draft (ready to adapt into the manuscript)

> Status: the "Data and Code Availability" subsection is **already written into the final
> `paper/manuscript_peerj.tex`** (within the complete Declarations section, L1371–1429) with **no
> remaining TODO block**. The paragraph in §1 below is retained as a record of that text; it is not a
> pending replacement task.
> **The `AUTHOR_TODO_…` placeholders listed in §2 below are genuine author action items for the
> repository/deposit; no DOI / URL / version is invented here.** The only verified external DOI is Dryad
> `10.5061/dryad.2ngf1vj4r` (cited in the original manuscript, from the task background).
> The licence choices are already decided by the authors (see §2, item 2) and are written into the
> paragraph below: code = MIT, data = CC0-1.0, upstream AERPAW measurements = their original Dryad
> licence.

---

## §1. English paragraph (ready to adapt)

```latex
\subsection*{Data and Code Availability}
The AERPAW air-to-ground path-loss measurements used for the large-scale channel
validation are publicly available from Dryad
(doi:10.5061/dryad.2ngf1vj4r)~\citep{gurses2026dryad}. The full 17\,GB raw
package exceeds the supplementary-file limits; the processed per-flight CSVs
(``f10.csv''--``f13.csv'') can be obtained from that deposit and are read by the
validation scripts through a \texttt{--csv-dir} argument. The upstream AERPAW
measurements remain governed by the original licence of the Dryad deposit and
are not redistributed here.

All code required to reproduce the results, together with the machine-readable
inputs and aggregated results behind every figure and table, is archived in a
public repository with a permanent Zenodo DOI:
repository \url{AUTHOR_TODO_REPOSITORY_URL}, archived release
doi:AUTHOR_TODO_ZENODO_DOI. The authoritative generator is
\texttt{sim_analysis\_3gpp.py} (3GPP TR~38.901 channel with a measured UWB
mobility profile); \texttt{opt\_gap\_3gpp.py}, \texttt{channel\_3gpp.py},
\texttt{validate\_aerpaw.py} and \texttt{aerpaw\_validation\_detail.py} produce
the optimality-gap, channel-calibration and measured-validation results,
respectively. Prototype scripts (\texttt{sim\_analysis.py}, the
\texttt{hrl\_airborne\_fm\_v1}--\texttt{v5} variants and \texttt{opt\_gap.py})
are retained for historical reference only and are not part of the reported
pipeline. Exact software versions (Python, CVXPY, CLARABEL, operating system)
are pinned in \texttt{repro/requirements.txt} and
\texttt{repro/environment.yml}:
AUTHOR_TODO_VERSION_STRING. The synthetic \texttt{--demo} self-check output is
written to separately named \texttt{*\_demo.*} files and is explicitly marked
\texttt{data\_mode="synthetic-demo"}; it is not the measured validation and must
not be cited as such.

A machine-readable subset of the aggregated results is supplied as
Supplementary Data~S1 (CSV/JSON only), well within the 50\,MB total /
30\,MB per-file supplementary-file limits; its per-file provenance is listed in
\texttt{repro/SUPPLEMENT\_MANIFEST.md} and the numeric-to-script mapping in
\texttt{repro/provenance.md}. The code is released under the MIT licence; the
machine-readable CSV/JSON data in Supplementary Data~S1, including the
self-collected UWB-derived mobility statistics, are released under CC0-1.0; the
upstream AERPAW measurements remain under the original licence of their Dryad
deposit.
```

---

## §2. Author notes / items needing a decision

1. **Route choice (resolved in the final manuscript):** an earlier draft of the manuscript once
   carried the note "Choose EITHER the repository/Zenodo route OR the Supplementary route, not both";
   this is **now resolved in the final manuscript**, which follows the **repository + Zenodo DOI**
   route (PeerJ CS requires code and raw data to be available at submission) and additionally provides
   a **Supplementary Data S1** (aggregated CSV/JSON). The genuine remaining action item is to supply
   the repository URL and Zenodo DOI in the deposit and `CITATION.cff` (see item 2).
2. **Remaining placeholder list (none may be fabricated):**
   - `AUTHOR_TODO_REPOSITORY_URL` — public repository URL.
   - `AUTHOR_TODO_ZENODO_DOI` — register the Zenodo deposit first, then fill this in; **never invent
     a DOI**.
   - `AUTHOR_TODO_VERSION_STRING` — the exact version string from `pip freeze` / `conda list`; a full
     frozen environment record is already available in `repro/requirements-frozen.txt`.
   - `Data S1` numbering and in-repository paths (if the supplementary route is used).
   - **Licences are already decided by the authors and are no longer placeholders:** code = **MIT**,
     data in `repro/supplement/` (all CSV/JSON, including the self-collected UWB-derived
     `measured_tracks.json`) = **CC0-1.0**, upstream AERPAW measured data = its **original Dryad
     licence**. `repro/LICENSE` and `repro/CITATION.cff` are synchronised by the lead.
3. **Manuscript declaration sections:** funder-role (Funding Statement), Competing Interests,
   Author Contributions / CRediT and Ethics are all complete in the final manuscript (no action
   needed).
4. **Consistency of reported values:** the sources of 13.3/227 ms, 17×, 0.06%, 21.7% and
   136,987/−0.02 dB/5.4 dB are in `repro/provenance.md`; until the ruling on the two independent
   timing runs (provenance §A) is made, do not make new timing assertions in the Data Availability
   statement.
5. **Keep the Dryad DOI:** `10.5061/dryad.2ngf1vj4r` is a real DOI (cited in the manuscript)
   and may be kept; however the final manuscript already states "The Dryad DOI alone does NOT satisfy
   this requirement", so a Zenodo DOI / repository / Data S1 is required in addition.
6. **UWB mobility statistics (recommended sentence, so reviewers do not assume data are missing):**
   the derived speed statistics `measured_tracks.json` ship with the repository / Data S1 under
   **CC0-1.0**, and the main simulation reads only that file; the external `E:\data` raw UWB data are
   needed **only** to re-run the `extract_measured_tracks.py` extraction script. The shipped derived
   JSON is CC0-1.0; its `summary.source` is still a bare path, so a source DOI / citation is still to
   be added, and redistribution of the raw `E:\data` source remains to be confirmed (`AUTHOR TODO`).
7. **Convergence-curve underlying data / multi-start wording (to avoid suspicion when compared with
   the supplement package):** the original run's per-point bytes for `convergence.png` were never
   written to disk, but the single-trajectory curve can be recovered bit-for-bit from the `seed=0` rows
   of `convergence_multistart_traces.csv` / `per_seed_traces["0"]`. This multi-start product is
   **another re-run ("subsequent multi-start convergence verification")**, not the original submission
   figure bytes, and discloses 148 failures in 600 solver calls (24.7%). If Data Availability mentions
   convergence data, use the "subsequent multi-start verification" wording and do not describe it as
   the original single-trajectory per-point log; see `repro/provenance.md` §D /
   `SUPPLEMENT_MANIFEST.md` §2.
8. **Redistribution of the per-flight AERPAW CSVs:** `f10..f13.csv` are ~20 MB each and could
   technically be included in Data S1 (still ≤50 MB total / ≤30 MB per file), but they remain under
   the original Dryad licence of the upstream data; they have not been copied or published here. If
   the authors decide to include them, state the subset scope and licence explicitly in the paragraph.
9. **Version-string source:** `AUTHOR_TODO_VERSION_STRING` must come from `pip freeze` / `conda list`
   in the **original runnable environment that generated the submission figures** (with cvxpy
   installed); **do not use versions from this typesetting machine or a later re-run environment**
   (this machine has no cvxpy; copying those versions would break reproduction).
