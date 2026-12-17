#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Data-prep ONLY: parse Mendeley A2G CIR v2 (DOI 10.17632/8p6r8ft4fz.2)
into L2 calibration-input parameters. Does NOT modify any simulation .py and
does NOT run any simulation.

Run with:
  "C:/Users/Administrator/.workbuddy/binaries/python/envs/default/Scripts/python.exe" parse_mendeley_cir.py
"""
import os, sys, json, hashlib, datetime
import numpy as np
import scipy.io as sio
import openpyxl

SIM_ROOT = "D:/ace/UAV通信/airborne_fm_sim"
sys.path.insert(0, SIM_ROOT)
import channel_3gpp as ch  # the real write-back target (path_loss_db L90-131)

HERE = "D:/ace/UAV通信/airborne_fm_sim/data_raw/mendeley_a2g_cir_v2"
BASE = os.path.join(HERE, "extracted", "Measured A2G Channel Dataset (CIR) in Multiple Sce")
OUT = os.path.join(SIM_ROOT, "repro", "supplement", "mendeley_cir_calibration_input.json")
ZIP = os.path.join(HERE, "mendeley_8p6r8ft4fz_v2.zip")

SCENARIOS = {
    "sports_field": ("Sports field", "SportsField"),
    "farmland": ("Farmland", "Farmland"),
    "over_water": ("Over-water", "OverWater"),
}
# File-suffix label. ONLY the 10 m altitude is literal-text confirmed in README;
# the second height is recorded by its file label "15" and is NOT asserted as an
# officially confirmed height. Report generically as "two flight altitudes".
HEIGHTS = ["10", "15"]

F_MEAS_HZ = 3.6e9
F_SYS_HZ = 3.5e9
FS_MEAS_HZ = 61.44e6
DT_TAP_NS = 1e9 / FS_MEAS_HZ  # 16.276 ns
FREQ_FOLD_DB = 20.0 * np.log10(F_SYS_HZ / F_MEAS_HZ)  # -0.2447 dB
CIR_NOISE_ABS_DB = -102.0   # CIR noise floor ~ -108 dB; gate 6 dB above it
PDP_GATE_DB = 20.0          # peak-relative gate for the PDP RMSDS cross-check


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def rel(path):
    return os.path.relpath(path, HERE).replace("\\", "/")


def stats(x, nd=3):
    x = np.asarray(x, dtype=float)
    x = x[np.isfinite(x)]
    if x.size == 0:
        return {"n": 0}
    return {
        "n": int(x.size),
        "mean": round(float(np.mean(x)), nd),
        "median": round(float(np.median(x)), nd),
        "std": round(float(np.std(x, ddof=0)), nd),
        "p10": round(float(np.percentile(x, 10)), nd),
        "p90": round(float(np.percentile(x, 90)), nd),
        "min": round(float(np.min(x)), nd),
        "max": round(float(np.max(x)), nd),
    }


def read_xlsx(path):
    """headers; row2 = RX GPS; rows3+ = one CIR snapshot per link.
    Columns: 1 lat, 2 lon, 3 alt(m), 4 time(s), 5 freq(GHz), 6 rate(MHz),
    7..206 = 200 CIR taps in dB (per README!/guidemanual.pdf)."""
    wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
    ws = wb.active
    it = ws.iter_rows(values_only=True)
    headers = [v for v in next(it) if v is not None]
    rx = next(it)
    snaps = []
    for row in it:
        if row[0] is None:
            continue
        snaps.append(dict(lat=float(row[0]), lon=float(row[1]), alt=float(row[2]),
                          t=float(row[3]), f_ghz=float(row[4]), fs_mhz=float(row[5]),
                          cir_db=np.array([float(v) for v in row[6:206] if v is not None])))
    wb.close()
    return headers, rx, snaps


def gps_to_d3(snap, rx_lat, rx_lon, rx_alt):
    dx = (snap["lon"] - rx_lon) * 111320.0 * np.cos(np.radians(rx_lat))
    dy = (snap["lat"] - rx_lat) * 111320.0
    dh = snap["alt"] - rx_alt
    return float(np.sqrt(dx * dx + dy * dy + dh * dh))


def k_from_cir(cir_db, gate_db=CIR_NOISE_ABS_DB):
    """Per-link measured small-scale Rice K via dominant-path/diffuse power ratio.
    p_i = 10^(CIR_dB_i/10). Noise gate keeps taps >= gate_db (absolute, CIR noise
    floor ~ -108 dB). Strongest gated tap (gw=0) is the specular LOS path;
    gw=1 folds the 16.27 ns LOS main lobe into the specular component."""
    p = np.power(10.0, cir_db / 10.0)
    keep = cir_db >= gate_db
    idx = int(np.argmax(np.where(keep, p, -np.inf)))
    out = {}
    for gw in (0, 1):
        lo, hi = max(0, idx - gw), min(p.size, idx + gw + 1)
        spec = p[lo:hi].sum()
        diffuse = p[keep].sum() - spec
        k_lin = spec / diffuse if diffuse > 0 else np.inf
        out[gw] = float(10.0 * np.log10(k_lin)) if np.isfinite(k_lin) else None
    out["peak_tap"] = idx
    out["n_kept"] = int(keep.sum())
    return out


def rmsds_from_pdp(pdp_db_row, delay_ns, gate_db=PDP_GATE_DB):
    """Cross-check only. RMSDS = sqrt(sum((tau-tbar)^2 p)/sum(p)),
    p = 10^(PDP_dB/10), gate = peak - gate_db. Threshold-sensitive; the
    dataset's own RMSDS_data/*.mat is used as the authoritative value."""
    pk = np.max(pdp_db_row)
    keep = pdp_db_row >= pk - gate_db
    p = np.power(10.0, pdp_db_row[keep] / 10.0)
    tau = delay_ns[keep]
    tot = p.sum()
    tbar = (tau * p).sum() / tot
    return float(np.sqrt(((tau - tbar) ** 2 * p).sum() / tot))


def model_pl(d3, d2, h_uav, h_user, f_hz, los_mask):
    """Call the ACTUAL channel_3gpp.path_loss_db() write-back point verbatim."""
    uav = np.stack([d2, np.zeros_like(d2), np.full_like(d2, h_uav)], axis=-1)
    user = np.stack([np.zeros_like(d2), np.zeros_like(d2), np.full_like(d2, h_user)], axis=-1)
    return np.asarray(ch.path_loss_db(f_hz, uav, user, los_mask), dtype=float)


def main():
    file_hashes = {"zip_sha256": sha256(ZIP), "zip_bytes": os.path.getsize(ZIP),
                   "extracted_files": {}}
    for root, _, files in os.walk(BASE):
        for fn in files:
            fp = os.path.join(root, fn)
            file_hashes["extracted_files"][rel(fp)] = {
                "sha256": sha256(fp), "bytes": os.path.getsize(fp)}

    groups = {}
    for gkey, (gdir, prefix) in SCENARIOS.items():
        for hsuf in HEIGHTS:
            key = f"{gkey}_h{hsuf}"
            xlsx = os.path.join(BASE, "DATASET", gdir, f"{prefix}_{hsuf}.xlsx")
            plmat = os.path.join(BASE, "Appendix", "PL_data", gdir, f"{prefix}_PL{hsuf}.mat")
            rmsmat = os.path.join(BASE, "Appendix", "RMSDS_data", gdir, f"{prefix}_RMSDS{hsuf}.mat")
            pdpdir = os.path.join(BASE, "Appendix", "PDP_data", gdir)
            pdp_path = os.path.join(pdpdir, f"{prefix}_PDP{hsuf}.mat")
            dly_path = os.path.join(pdpdir, f"{prefix}_PDP{hsuf}_delay.mat")
            tim_path = os.path.join(pdpdir, f"{prefix}_PDP{hsuf}_time.mat")

            headers, rx, snaps = read_xlsx(xlsx)
            pl = sio.loadmat(plmat)[f"{prefix}_PL{hsuf}"]
            rms = sio.loadmat(rmsmat)[f"{prefix}_RMSDS{hsuf}"]
            pdp_db = sio.loadmat(pdp_path)[f"{prefix}_PDP{hsuf}"]
            delay_ns = sio.loadmat(dly_path)[f"{prefix}_PDP{hsuf}_delay"].ravel()
            time_s = sio.loadmat(tim_path)[f"{prefix}_PDP{hsuf}_time"].ravel()

            d3_pl, pl_meas = pl[0].astype(float), pl[1].astype(float)
            d3_rms, rmsds_author = rms[0].astype(float), rms[1].astype(float)
            n = min(len(snaps), len(d3_pl), len(d3_rms), pdp_db.shape[0])
            snaps = snaps[:n]
            d3_pl, pl_meas = d3_pl[:n], pl_meas[:n]
            d3_rms, rmsds_author = d3_rms[:n], rmsds_author[:n]
            pdp_db = pdp_db[:n]

            rx_lat, rx_lon, h_user = float(rx[0]), float(rx[1]), float(rx[2])
            h_uav_arr = np.array([s["alt"] for s in snaps], dtype=float)
            dh_arr = h_uav_arr - h_user
            d2_arr = np.sqrt(np.maximum(d3_pl ** 2 - dh_arr ** 2, 0.0))
            gps_check = np.array([gps_to_d3(s, rx_lat, rx_lon, h_user) for s in snaps])

            # ---- K factor per link (from CIR) ----
            kres = [k_from_cir(s["cir_db"]) for s in snaps]
            k0 = np.array([r[0] for r in kres if r[0] is not None])
            k1 = np.array([r[1] for r in kres if r[1] is not None])
            peak_taps = [r["peak_tap"] for r in kres]

            # ---- RMSDS: author value (authoritative) + PDP cross-check ----
            rmsds_calc = np.array([rmsds_from_pdp(pdp_db[i], delay_ns) for i in range(n)])

            # ---- PL offset: fit ONE additive constant to TR38.901 std formula ----
            # Fit entirely at the measurement frequency (3.6 GHz); additive offset
            # is frequency-invariant because both measurement and path_loss_db carry
            # the same 20log10(f) term. residual below is mean-zero at 3.6 GHz.
            pl_std_36_los = model_pl(d3_pl, d2_arr, h_uav_arr, h_user, F_MEAS_HZ,
                                     np.ones(n, dtype=bool))
            pl_std_36_nlos = model_pl(d3_pl, d2_arr, h_uav_arr, h_user, F_MEAS_HZ,
                                      np.zeros(n, dtype=bool))
            offset_los = float(np.mean(pl_meas - pl_std_36_los))
            resid_los = pl_meas - pl_std_36_los - offset_los
            offset_nlos = float(np.mean(pl_meas - pl_std_36_nlos))
            resid_nlos = pl_meas - pl_std_36_nlos - offset_nlos

            groups[key] = {
                "scenario": gkey,
                "altitude_label": f"file suffix {hsuf}",
                "altitude_note": ("10 m is the only altitude literally confirmed in README; "
                                  "the other height is recorded by file label only and is "
                                  "reported generically as 'two flight altitudes'."),
                "source_files": {
                    "cir_xlsx": rel(xlsx), "pl_mat": rel(plmat),
                    "rmsds_mat": rel(rmsmat), "pdp_mat": rel(pdp_path),
                    "pdp_delay_mat": rel(dly_path), "pdp_time_mat": rel(tim_path)},
                "n_links": int(n),
                "measurement": {
                    "carrier_GHz": 3.6, "sample_rate_MHz": 61.44,
                    "tap_spacing_ns": round(float(DT_TAP_NS), 3),
                    "rx_alt_m": h_user,
                    "tx_alt_m_per_link": stats(h_uav_arr, 2),
                    "d3_slant_range_m": stats(d3_pl, 2),
                    "gps_vs_mat_d3_max_abs_diff_m": round(float(np.max(np.abs(gps_check - d3_pl))), 4),
                    "pl_measured_dB": stats(pl_meas, 2),
                    "header_columns": headers,
                    "xls_row_semantics": ("row1 header; row2 RX GPS; rows3+ one CIR snapshot "
                                          "per link, cols 7-206 = 200 CIR taps in dB")},
                "pl_offset": {
                    "fit_definition": ("offset = mean(PL_measured - PL_TR38901_std); ONE "
                                       "additive constant, slopes/intercepts untouched"),
                    "write_back_point": ("channel_3gpp.py::path_loss_db() L116-124 function "
                                         "body literal (NOT L32-36 unreferenced constants)"),
                    "los_assumption": ("LOS branch used (open-field A2G scenarios; the dataset "
                                       "provides no LOS/NLOS labels). NLOS sensitivity reported."),
                    "fit_at_measurement_freq_GHz": 3.6,
                    "offset_additive_dB": round(offset_los, 4),
                    "frequency_fold_db": round(float(FREQ_FOLD_DB), 4),
                    "offset_final_for_3p5GHz_system_dB": round(offset_los, 4),
                    "residual_std_dB": round(float(np.std(resid_los, ddof=0)), 4),
                    "residual_mae_dB": round(float(np.mean(np.abs(resid_los))), 4),
                    "residual_mean_dB": round(float(np.mean(resid_los)), 6),
                    "shadow_sigma_candidate_dB": round(float(np.std(resid_los, ddof=0)), 4),
                    "nlos_sensitivity": {
                        "offset_additive_dB": round(offset_nlos, 4),
                        "residual_std_dB": round(float(np.std(resid_nlos, ddof=0)), 4),
                        "residual_mae_dB": round(float(np.mean(np.abs(resid_nlos))), 4)}},
                "rmsds_ns": {
                    "authoritative_source": "Appendix/RMSDS_data/<scene>/<tag>_RMSDS<h>.mat",
                    "method_author": ("dataset-derived RMSDS (row2 of .mat); noise handling "
                                      "not documented in README/guidemanual"),
                    "author_mat": stats(rmsds_author, 2),
                    "crosscheck_from_pdp": {
                        "method": ("sqrt(sum((tau-tbar)^2 p)/sum(p)), p=10^(PDP_dB/10), "
                                   "peak-20dB gate; threshold-sensitive"),
                        "pdp_gate_db_below_peak": PDP_GATE_DB,
                        "computed": stats(rmsds_calc, 2),
                        "mae_vs_author_ns": round(float(np.mean(np.abs(rmsds_calc - rmsds_author))), 2),
                        "note": ("no single gate reproduces author values across all groups "
                                 "(author method undocumented); use author_mat for calibration")}},
                "k_factor": {
                    "scope": ("measured small-scale K per CIR snapshot (link); NOT the synthetic "
                              "fading_calib.json::measured_k_dB=11.2443"),
                    "method_primary": ("dominant-path/diffuse power ratio: K_dB=10log10(P_spec/P_diff), "
                                       "p_i=10^(CIR_dB_i/10), taps>=%.0f dB, strongest gated tap as "
                                       "specular (gw=0)" % CIR_NOISE_ABS_DB),
                    "why_not_power_second_moment": ("the literal 2nd-moment estimator m2=Var(p)/E(p)^2 "
                                       "collapses on a delay-ordered PDP (taps are not i.i.d. Rice "
                                       "envelope samples), so the specular/diffuse moment ratio is used"),
                    "noise_gate_db_absolute": CIR_NOISE_ABS_DB,
                    "circ_noise_floor_db_approx": -108.0,
                    "k_gw0_dB": stats(k0, 3),
                    "k_gw1_dB": stats(k1, 3),
                    "k_gw1_definition": ("specular = strongest tap +/- 1 (16.27 ns LOS main lobe folded in)"),
                    "peak_tap_median": int(np.median(peak_taps)),
                    "n_kept_taps_median": int(np.median([r["n_kept"] for r in kres]))}}

    result = {
        "artifact": "mendeley_cir_calibration_input",
        "generated_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "generated_by": "data_raw/mendeley_a2g_cir_v2/parse_mendeley_cir.py",
        "purpose": ("L1 external measured raw -> L2 calibrated model parameters. Data "
                    "preparation only; no simulation run, no simulation .py modified."),
        "source": {
            "dataset": "Measured A2G Channel Dataset (CIR) in Multiple Scenarios",
            "doi": "10.17632/8p6r8ft4fz.2", "version": 2, "license": "CC BY 4.0",
            "download_url": "https://data.mendeley.com/public-api/zip/8p6r8ft4fz/download/2",
            "landing_page": "https://data.mendeley.com/datasets/8p6r8ft4fz/2",
            "note": "v1 (...fz.1) is superseded and was NOT downloaded or cited."},
        "data_provenance": {
            "measurement_carrier_GHz": 3.6,
            "measurement_bandwidth_MHz": 61.44,
            "bandwidth_semantics": ("61.44 MHz is the measurement sampling/acquisition "
                                    "bandwidth that sets the PDP tap spacing (16.276 ns); it "
                                    "is NOT the simulation per-link bandwidth (10 MHz) and "
                                    "must not be conflated."),
            "scenarios": ["sports_field", "farmland", "over_water"],
            "flight_altitudes": ("two flight altitudes; only the 10 m level is literally "
                                 "confirmed in the dataset README, the second is labelled "
                                 "by its file suffix and is not asserted as officially confirmed."),
            "site": "Nanjing University of Aeronautics and Astronautics (per guidemanual.pdf)"},
        "frequency_policy": {
            "system_operating_point_Hz": F_SYS_HZ,
            "measurement_carrier_Hz": F_MEAS_HZ,
            "fold_term": "20log10(3.5/3.6)",
            "fold_db": round(float(FREQ_FOLD_DB), 4),
            "explanation": ("F_HZ stays 3.5 GHz. path_loss_db() contains the same 20log10(f) "
                            "term as the measurement, so the fitted additive PL offset is "
                            "frequency-invariant: (PL_meas@3.6 - FOLD) - PL_std@3.5 equals "
                            "PL_meas@3.6 - PL_std@3.6. Fit is therefore done at 3.6 GHz and "
                            "the resulting constant is written into the 3.5 GHz system.")},
        "three_layer_attribution": {
            "L1": "Mendeley CIR v2 raw .xlsx/.mat (this download, hashed below)",
            "L2": "fitted PL offset / small-scale K / RMSDS in this JSON",
            "L3": "simulation outputs (produced later by team-lead after load-experiment closeout)"},
        "file_hashes": file_hashes,
        "environment": {"python": "3.13.14", "numpy": "2.5.2", "scipy": "1.18.0",
                        "openpyxl": "3.1.5", "xlrd": "2.0.2",
                        "note": ("archive ships .xlsx (not .xls as the brief stated); parsed "
                                 "with openpyxl. xlrd 2.0.2 installed into the designated env "
                                 "but not required for .xlsx.")},
        "groups": groups,
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    print("WROTE", OUT)
    for k, v in groups.items():
        po, kk, rr = v["pl_offset"], v["k_factor"], v["rmsds_ns"]
        print(f"{k:20s} n={v['n_links']:3d} offset={po['offset_additive_dB']:7.3f}dB "
              f"resid_std={po['residual_std_dB']:5.3f}dB resid_mu={po['residual_mean_dB']:.4f} "
              f"K0_med={kk['k_gw0_dB']['median']:5.2f} K1_med={kk['k_gw1_dB']['median']:5.2f}dB "
              f"RMSDS_author_med={rr['author_mat']['median']:5.1f}ns")


if __name__ == "__main__":
    main()
