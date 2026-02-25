#!/usr/bin/env python3
"""
Generate percentile tables from Fenton 2025 LMS parameters.

Computes weight, length, and head circumference values at the 3rd, 10th, 25th,
50th, 75th, 90th, and 97th percentiles for each gestational age (daily resolution)
using the LMS method.

Source: Fenton TR, et al. (2025) — LMS parameters from the official
"2025 Fenton Growth Chart Clinical Calculator v1.1.xlsx"
"""

import csv
import math
import os
from scipy.stats import norm

DATA_FILE = os.path.join(os.path.dirname(__file__), "data", "fenton2025_lmsdata.csv")
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "output")

PERCENTILES = [3, 10, 25, 50, 75, 90, 97]
Z_SCORES = {p: norm.ppf(p / 100) for p in PERCENTILES}

MEASURE_LABELS = {"weight": "kg", "length": "cm", "head_circ": "cm"}
GENDER_LABELS = {"f": "girls", "m": "boys"}


def lms_to_value(L, M, S, z):
    """Convert LMS parameters and z-score to a measurement value.

    X = M * (1 + L*S*Z)^(1/L)  when L != 0
    X = M * exp(S*Z)            when L == 0
    """
    if abs(L) < 1e-10:
        return M * math.exp(S * z)
    else:
        return M * (1 + L * S * z) ** (1 / L)


def format_age_weeks(age_float):
    """Convert fractional weeks to 'WW+D' format (e.g. 22+0, 22+1, ...)."""
    weeks = int(age_float)
    days = round((age_float - weeks) * 7)
    if days == 7:
        weeks += 1
        days = 0
    return f"{weeks}+{days}"


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # Read LMS data
    rows = []
    with open(DATA_FILE, newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)

    # Compute percentiles for each row
    results = []
    for row in rows:
        L = float(row["L"])
        M = float(row["M"])
        S = float(row["S"])
        age = float(row["age"])
        gender = row["gender"]
        measure = row["measure"]
        measure_units = row["measure_units"]

        entry = {
            "gender": gender,
            "gender_label": GENDER_LABELS[gender],
            "measure": measure,
            "measure_units": measure_units,
            "age_weeks": age,
            "age_display": format_age_weeks(age),
        }

        for p in PERCENTILES:
            z = Z_SCORES[p]
            value = lms_to_value(L, M, S, z)
            # Round appropriately: weight in grams to 1 decimal, cm to 2
            if measure == "weight":
                value = round(value, 1)
            else:
                value = round(value, 2)
            entry[f"P{p}"] = value

        results.append(entry)

    # CSV column headers
    pct_cols = [f"P{p}" for p in PERCENTILES]
    fieldnames = ["gender", "measure", "measure_units", "age_weeks", "age_display"] + pct_cols

    # Write combined file
    combined_path = os.path.join(OUTPUT_DIR, "all_percentiles.csv")
    with open(combined_path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(results)
    print(f"Written: {combined_path} ({len(results)} rows)")

    # Write per-sex files
    for gender_code, gender_label in GENDER_LABELS.items():
        subset = [r for r in results if r["gender"] == gender_code]
        path = os.path.join(OUTPUT_DIR, f"{gender_label}_percentiles.csv")
        with open(path, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
            writer.writeheader()
            writer.writerows(subset)
        print(f"Written: {path} ({len(subset)} rows)")


if __name__ == "__main__":
    main()
