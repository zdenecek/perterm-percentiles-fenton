# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Medical data project that generates and displays Fenton 2025 growth percentile tables for premature infants (22–50 weeks gestational age). Two main outputs: generated CSV percentile tables and an interactive web app.

## Key Commands

```bash
# Generate percentile CSV files (requires scipy)
pip install scipy
python generate_percentiles.py
# Outputs to output/boys_percentiles.csv, output/girls_percentiles.csv, output/all_percentiles.csv
```

Deployment to GitHub Pages is automatic on push to `main` via `.github/workflows/deploy.yml`.

## Architecture

- **`data/fenton2025_lmsdata.csv`** — Source LMS (Lambda-Mu-Sigma) parameters at daily resolution. Origin: third-party extract of the Fenton 2025 clinical calculator (no longer online). Owned by Dr. Fenton / University of Calgary and not covered by LICENSE; see DATA_NOTICE.md and keep the attribution footer in index.html.
- **`generate_percentiles.py`** — Python script that reads LMS CSV and computes percentile values (P3–P97) using scipy
- **`index.html`** — Self-contained single-page web app with the LMS data embedded as a JSON array. Computes percentiles client-side using the LMS formula. No build step or dependencies.

## LMS Method

The core formula: `X = M × (1 + L×S×Z)^(1/L)` (or `M × exp(S×Z)` when L≈0), where Z is the z-score for a given percentile. This converts the three parameters (L, M, S) at each gestational age into concrete measurement values.

## Data Notes

- Ages in the CSV are in fractional weeks (1/7 increments = daily). The `.5` week entries (22.5, 23.5) are half-day artifacts and are excluded from the web app display.
- Length data starts at 23w4d; weight and head circumference start at 22w4d.
- Weight is in grams (displayed as integers), length and head circumference in cm (1 decimal).
