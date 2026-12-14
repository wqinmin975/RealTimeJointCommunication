# AERPAW real UAV air-to-ground measurement data set — acquisition and validation guide

This directory is where the **real measured UAV air-to-ground (A2G) channel data** is placed, to
perform the "ultimate measured validation" of the manuscript's TR 38.901 ULA/ULA-LoS large-scale
path-loss model. The small-scale Rician K factor has already been cross-validated against the official
5G Toolbox `nrCDLChannel` (`calibrate_official_fading.py`); this project supplies the **large-scale**
measured validation.

## Selected data set

**AERPAW — Air-to-Ground Channel Sounding and Path Loss Measurements at 3.4 GHz**
(Dryad DOI: `10.5061/dryad.2ngf1vj4r`)

- Real SDR channel-sounding campaign: UAV receiver at ~60 m AGL, fixed ground transmitter at
  3.4 GHz, rural environment (Lake Wheeler test site).
- 4 flights (2 repeated straight lines + 2 repeated zig-zags), including raw I/Q and processed CSV.
- Each row of the processed CSV contains:
  `measurement_id, campaign_id, timestamp_utc, time_s, rx_latitude,
  rx_longitude, rx_altitude_agl_m, tx_latitude, tx_longitude,
  tx_altitude_agl_m, heading_deg, uav2ground_dist, path_loss_db`

This data set is one of the publicly catalogued, curated A2G measurement sets in Nature npj Wireless
2026 (Raouf et al., "Curated Wireless Datasets for Aerial Networks Research") and may be cited
directly.

## Acquisition steps (one-time, on a machine with internet access)

> Note: the sandbox cannot fetch the data directly — the CSVs are packaged only inside the 17 GB
> `data.tar.gz`, and Dryad's single-file endpoint (`/downloads/file_stream/`) requires a session
> cookie. Download/unpack is therefore done locally or on a server; `validate_aerpaw.py` then reads
> the processed CSVs.

```bash
# 1. Download data.tar.gz from the Dryad deposit (doi:10.5061/dryad.2ngf1vj4r), then:
tar -xzf data.tar.gz
# 2. Copy f10.csv .. f13.csv into this directory (aerpaw_data/).
```

Run the validation (it automatically concatenates all `f1*.csv` files):

```bash
python validate_aerpaw.py --csv-dir aerpaw_data \
    --out-json aerpaw_validation.json --out-png aerpaw_validation.png
```

Interpret the outputs in `aerpaw_validation.json`:

- `rmse_expected_db` / `bias_expected_db`: measured vs. the model's LOS-probability-weighted
  predicted path loss.
- `rmse_los_db` / `rmse_nlos_db`: for the subsets the model classifies as LOS / NLOS, respectively.
- `frac_model_los`: fraction classified as LOS by the model; should follow the trend of the measured
  LOS fraction.

## Self-consistency demo (no raw data needed; validates the pipeline itself)

```bash
python validate_aerpaw.py --demo
```

This mode uses the model itself to generate AERPAW-style synthetic samples (60 m AGL, 3.4 GHz, with
added shadowing / measurement noise) and runs the same metric pipeline. **It is a self-consistency
check only, not a real measured validation.**

> **Filename isolation (reproduction-package fix):** `--demo` now writes only
> `aerpaw_validation_demo.json` / `aerpaw_validation_demo.png` and **never overwrites**
> `aerpaw_validation.*`; if explicitly asked to write a real output name it exits with an error. The
> output JSON carries `data_mode="synthetic-demo"`, `is_real_measurement=false` and a `notice`, so
> synthetic numbers cannot be mistaken for the measured 136,987-sample / −0.02 dB / 5.4 dB result.

## Relationship to the rest of the code

- `channel_38901_fading.py`: small-scale fading (NLOS Rayleigh deep-fade branch added).
- `calibrate_official_fading.py`: small-scale cross-validation against the official 5G Toolbox.
- `validate_aerpaw.py`: large-scale validation against real AERPAW measurements (this directory).

## Data licence

The upstream AERPAW measured data set is governed by its **original licence at the Dryad deposit**
(doi:[10.5061/dryad.2ngf1vj4r](https://doi.org/10.5061/dryad.2ngf1vj4r)). The raw per-flight CSVs
are not redistributed in this repository.
