"""Build a trace-shaped demand proxy from the Microsoft Azure LLM Inference
Trace 2024 (DynamoLLM, HPCA'25) and persist it as repro/supplement/azure_trace_demand.json.

This script is the provenance generator for the (40, 5) demand array injected
into ``sim_analysis_3gpp.py::main`` and ``opt_gap_3gpp.py::build_scenario``.

Data source (official, CC BY 4.0, no independent DOI):
    repo : https://github.com/Azure/AzurePublicDataset
    page : https://github.com/Azure/AzurePublicDataset/blob/master/AzureLLMInferenceDataset2024.md
    file : AzureLLMInferenceTrace_code_1week.csv
    url  : https://github.com/Azure/AzurePublicDataset/releases/download/dataset-llm-2024/AzureLLMInferenceTrace_code_1week.csv
    size : 691,989,454 bytes (verified 2026-12 via HTTP HEAD; Accept-Ranges: bytes)
    cite : J. Stojkovic, C. Zhang, I. Goiri, J. Torrellas, E. Choukse,
           "DynamoLLM: Designing LLM Inference Clusters for Performance and
           Energy Efficiency", HPCA 2025, arXiv:2408.00741.

Method (author-locked decision §7.2, "caliber A"):
    - Only the official ContextTokens field is used (not GeneratedTokens).
    - Five USERS = five DIFFERENT DATES of the same 'code' service trace.
    - Each user = one contiguous 4.0 s window, anchored at 12:00:00 UTC of its
      date, split into 40 bins of DT = 0.1 s.  C_t = sum(ContextTokens) in bin t.
    - s(t) = C_t / mean_t(C_t)   (shape only; mean = 1).
    - d(t) = clip(DEMAND_REF * s(t), DEMAND_LO, DEMAND_HI)
             with DEMAND_REF=46, DEMAND_LO=30, DEMAND_HI=62 (Mb/s).
    - Proxy assumption: d_raw(t) = C_t * b * 8 / DT / 1e6 (Mb/s), where b
      (bytes/token) and DT=0.1 s are explicit PROXY assumptions.  The linear
      mean-calibration cancels the absolute values of b and DT; only the
      temporal shape of the trace survives.  This is a "trace-shaped demand
      proxy calibrated to the feasible region", NOT measured wireless traffic.

Only byte-range slices of the remote CSV are downloaded (binary search on the
timestamp-sorted file); the full ~660 MB file is never materialised locally.

Report wording (locked 2026-12): the pre-clip target mean is 46 Mb/s; after
clipping to [30, 62] Mb/s the REALISED mean is 40.95 Mb/s and 166/200 (83%)
cells sit exactly at one of the two bounds.  These are clipped-proxy statistics,
not measured wireless traffic; do not describe the proxy as "mean 46 Mb/s" in
the final paper without stating the realised post-clip mean.

C_t persistence: the per-bin integer ContextToken sums C_t (40 x 5) are computed
in ``main()`` as ``series`` but the shipped JSON does not embed them.  A rerun
requires live byte-range access to the release asset; when that source is not
reachable the bins MUST NOT be reconstructed by any other means (no fabrication).
"""
import json
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

URL = ("https://github.com/Azure/AzurePublicDataset/releases/download/"
       "dataset-llm-2024/AzureLLMInferenceTrace_code_1week.csv")
FILE_SIZE = 691989454
HERE = Path(__file__).resolve().parent
OUT = HERE / "repro" / "supplement" / "azure_trace_demand.json"

DT = 0.1
N_STEPS = 40
WINDOW_SECONDS = 4.0
DEMAND_REF, DEMAND_LO, DEMAND_HI = 46.0, 30.0, 62.0
ANCHOR = "12:00:00"                      # fixed, reproducible time-of-day
DATES = ["2024-05-10", "2024-05-11", "2024-05-12", "2024-05-13", "2024-05-14"]

_cache = {}


def fetch(start, end):
    """Fetch bytes [start, end] via curl following redirects (verified env)."""
    cmd = ["curl", "-sL", "--max-time", "180", "-r", f"{start}-{end}", URL]
    data = subprocess.run(cmd, capture_output=True, check=True).stdout
    return data


def first_full_line(chunk):
    """Return (first_timestamp_str, first_line_bytes) after the partial head."""
    i = chunk.find(b"\n")
    if i < 0:
        return None, None
    rest = chunk[i + 1:]
    j = rest.find(b"\n")
    if j < 0:
        return None, None
    line = rest[:j]
    return line.split(b",")[0].decode("ascii", "replace"), line


def ts_at_offset(off):
    if off in _cache:
        return _cache[off]
    chunk = fetch(off, off + 8191)
    ts, _ = first_full_line(chunk)
    _cache[off] = ts
    return ts


def find_offset_at_or_after(target_ts):
    """Binary search: smallest byte offset whose first full row ts >= target."""
    lo, hi = 0, FILE_SIZE - 1
    # sanity: file must be monotonic (head < target <= tail region)
    while hi - lo > 1:
        mid = (lo + hi) // 2
        ts = ts_at_offset(mid)
        if ts is None:
            # tiny chunk with no complete line: nudge forward
            ts = ts_at_offset(mid + 64)
        if ts >= target_ts:
            hi = mid
        else:
            lo = mid
    return hi


def parse_window(target_dt):
    """Return list of (timestamp_dt, context_tokens) in [target, target+4s)."""
    target_ts = target_dt.strftime("%Y-%m-%d %H:%M:%S.%f+00:00")
    off = find_offset_at_or_after(target_ts)
    start = max(0, off - 32768)
    raw = fetch(start, start + 262144)       # 256 KB >> one 4 s window (~4 KB)
    rows = []
    for line in raw.split(b"\n")[1:]:        # skip partial first line
        if not line.strip():
            continue
        parts = line.split(b",")
        if len(parts) < 2:
            continue
        ts_s = parts[0].decode("ascii", "replace").strip()
        try:
            ts = datetime.strptime(ts_s, "%Y-%m-%d %H:%M:%S.%f%z")
        except ValueError:
            continue
        if ts < target_dt:
            continue
        if ts >= target_dt + timedelta(seconds=WINDOW_SECONDS):
            break
        try:
            ctx = int(parts[1])
        except ValueError:
            continue
        rows.append((ts, ctx))
    return rows, off


def bin_context_tokens(rows, target_dt):
    sums = [0] * N_STEPS
    counts = [0] * N_STEPS
    for ts, ctx in rows:
        rel = (ts - target_dt).total_seconds()
        k = int(rel / DT)
        if 0 <= k < N_STEPS:
            sums[k] += ctx
            counts[k] += 1
    return sums, counts


def main():
    series, meta_dates = [], []
    for date in DATES:
        anchor_dt = datetime.strptime(f"{date} {ANCHOR}", "%Y-%m-%d %H:%M:%S") \
                    .replace(tzinfo=timezone.utc)
        rows, off = parse_window(anchor_dt)
        sums, counts = bin_context_tokens(rows, anchor_dt)
        series.append(sums)
        meta_dates.append(dict(
            date=date, anchor_utc=anchor_dt.isoformat(),
            window_seconds=WINDOW_SECONDS, bin_width_s=DT,
            byte_offset_approx=off, n_requests=len(rows),
            empty_bins=sum(1 for c in counts if c == 0),
            min_bin_requests=min(counts), max_bin_requests=max(counts),
            context_sum_total=sum(sums)))
        print(f"[{date}] offset~{off}  requests={len(rows)}  "
              f"empty_bins={meta_dates[-1]['empty_bins']}  "
              f"ctx_sum={sum(sums)}  C_t[0:5]={sums[:5]}", flush=True)

    # s(t) = C_t / mean ; d(t) = clip(46*s, 30, 62)  ->  (40, 5)
    demand_cols, stats = [], []
    for j, sums in enumerate(series):
        mean_c = sum(sums) / N_STEPS
        if mean_c <= 0:
            raise RuntimeError(f"date {DATES[j]}: zero context tokens in window")
        s = [c / mean_c for c in sums]
        d = [min(DEMAND_HI, max(DEMAND_LO, DEMAND_REF * v)) for v in s]
        demand_cols.append(d)
        n_clip = sum(1 for v in s if DEMAND_REF * v < DEMAND_LO or DEMAND_REF * v > DEMAND_HI)
        n_hi = sum(1 for v in s if DEMAND_REF * v > DEMAND_HI)
        n_lo = sum(1 for v in s if DEMAND_REF * v < DEMAND_LO)
        stats.append(dict(date=DATES[j], min=min(d), mean=sum(d) / N_STEPS,
                          max=max(d), n_clipped=n_clip,
                          clip_fraction=n_clip / N_STEPS,
                          clip_hi=n_hi, clip_lo=n_lo))
    demand = [[demand_cols[j][t] for j in range(len(DATES))] for t in range(N_STEPS)]

    payload = dict(
        schema_version=1,
        generator_script=Path(__file__).name,
        source=dict(
            dataset="Microsoft Azure LLM Inference Trace 2024",
            repository="https://github.com/Azure/AzurePublicDataset",
            documentation=("https://github.com/Azure/AzurePublicDataset/blob/"
                           "master/AzureLLMInferenceDataset2024.md"),
            download_url=URL,
            file_name="AzureLLMInferenceTrace_code_1week.csv",
            file_bytes=FILE_SIZE,
            license="CC BY 4.0 (repo LICENSE; no independent dataset DOI)",
            citation=("J. Stojkovic, C. Zhang, I. Goiri, J. Torrellas, E. Choukse, "
                      "'DynamoLLM: Designing LLM Inference Clusters for "
                      "Performance and Energy Efficiency', HPCA 2025, "
                      "arXiv:2408.00741"),
            columns_used=["TIMESTAMP", "ContextTokens"],
            columns_ignored=["GeneratedTokens"],
            verified_on="2026-12-15",
        ),
        method=dict(
            caliber="A (ContextTokens only)",
            users="5 users = 5 different dates of the 'code' service trace",
            window="contiguous 4.0 s anchored at 12:00:00 UTC per date",
            n_steps=N_STEPS, dt_s=DT,
            formula_raw="d_raw(t) = C_t * b * 8 / DT / 1e6  [Mb/s]",
            formula_shape="s(t) = C_t / mean_t(C_t)",
            formula_final=("d(t) = clip(DEMAND_REF * s(t), DEMAND_LO, DEMAND_HI)"),
            DEMAND_REF=DEMAND_REF, DEMAND_LO=DEMAND_LO, DEMAND_HI=DEMAND_HI,
            proxy_assumption=("b (bytes/token) and DT=0.1 s are explicit proxy "
                              "assumptions; the linear mean-calibration cancels "
                              "their absolute values, so only the trace temporal "
                              "shape survives. This is a trace-shaped demand "
                              "proxy calibrated to the feasible region, NOT "
                              "measured wireless traffic."),
            pre_clip_target_mean_Mb_s=DEMAND_REF,
            realised_post_clip_mean_Mb_s=round(
                sum(v for col in demand for v in col) / (N_STEPS * len(DATES)), 6),
            cells_at_bounds=sum(1 for col in demand for v in col
                                if v == DEMAND_LO or v == DEMAND_HI),
            cells_total=N_STEPS * len(DATES),
            clip_wording=("Pre-clip target mean 46 Mb/s; post-clip realised mean "
                          "%.2f Mb/s; %d/%d (%.0f%%) cells at the 30/62 Mb/s "
                          "bounds. Report the realised post-clip mean, not 46."
                          % (sum(v for col in demand for v in col)
                             / (N_STEPS * len(DATES)),
                             sum(1 for col in demand for v in col
                                 if v == DEMAND_LO or v == DEMAND_HI),
                             N_STEPS * len(DATES),
                             100.0 * sum(1 for col in demand for v in col
                                         if v == DEMAND_LO or v == DEMAND_HI)
                             / (N_STEPS * len(DATES)))),
        ),
        date_slices=meta_dates,
        demand_shape=[N_STEPS, len(DATES)],
        context_tokens_bins=series,   # 40 x 5 integer C_t, rebuilt from source
        demand=demand,
        per_user_stats=stats,
    )
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"[saved] {OUT}")
    for st in stats:
        print(f"  {st['date']}: min={st['min']:.3f} mean={st['mean']:.3f} "
              f"max={st['max']:.3f} clip={st['n_clipped']}/{N_STEPS} "
              f"({st['clip_fraction']*100:.1f}%) hi/lo={st['clip_hi']}/{st['clip_lo']}")


if __name__ == "__main__":
    main()
