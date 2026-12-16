# Fenton 2025 Percentile Tables

Percentile lookup tables for premature infant growth measurements (weight, length, head circumference) based on the **Fenton 2025** growth charts, at **daily gestational age resolution** from 22+0 to 50+0 weeks.

**Live app:** https://zdenecek.github.io/perterm-percentiles-fenton/

## Why

Existing tools (e.g. peditools.org/fenton2025) perform value → percentile lookups. This project provides the **reverse**: percentile → value tables, so clinicians can quickly see what the 3rd, 10th, 25th, 50th, 75th, 90th, and 97th percentile values are at each gestational age.

## Web App

Open `index.html` or visit the [live app](https://zdenecek.github.io/perterm-percentiles-fenton/) to use the interactive percentile calculator:

- Select sex, gestational age (weeks + days), and enter weight/length/head circumference
- See the patient's computed percentile and z-score
- Browse reference tables (P3–P97) for boys and girls at daily resolution
- Selected gestational age row is highlighted

## Data Source

LMS parameters of the Fenton 2025 charts:

> Fenton TR, Elmrayed S, Alshaikh BN. Fenton third-generation growth charts of preterm infants without abnormal fetal growth: a systematic review and meta-analysis. *Paediatr Perinat Epidemiol.* 2025;39(6):543-555. https://doi.org/10.1111/ppe.70035

The values come from the "2025 Fenton Growth Chart Clinical Calculator v1.1" spreadsheet (University of Calgary), via a public third-party CSV extract that is no longer online.

**The data is not covered by this repository's license.** It belongs to Dr. Tanis Fenton and the University of Calgary. To get the data for your own use, contact the authors (see the [Fenton growth chart site](https://ucalgary.ca/resource/preterm-growth-chart/preterm-growth-chart)). See [DATA_NOTICE.md](DATA_NOTICE.md).

This project is independent and not endorsed by the authors. It is not a medical device.

The CSV contains 1150 rows with daily resolution (1/7 week steps), covering 22.5–50 weeks gestational age, for boys and girls, across weight (kg), length (cm), and head circumference (cm).

## Mathematical Method

Values are computed from LMS parameters using the standard LMS method:

- When **L ≠ 0**: `X = M × (1 + L × S × Z)^(1/L)`
- When **L = 0**: `X = M × exp(S × Z)`

Where **Z** is the z-score corresponding to each percentile (e.g. Z = −1.88079 for P3, Z = 0 for P50, Z = 1.88079 for P97).

Reference: Cole TJ, Green PJ. "Smoothing reference centile curves: the LMS method and penalized likelihood." *Statistics in Medicine* 1992;11(10):1305–1319.

## CSV Generation

Optionally generate static CSV percentile tables. Requirements: Python 3.7+ with `scipy`.

```bash
pip install scipy
python generate_percentiles.py
```

### Output Files

Generated in the `output/` directory:

| File | Description |
|---|---|
| `all_percentiles.csv` | Combined table for both sexes |
| `boys_percentiles.csv` | Boys only |
| `girls_percentiles.csv` | Girls only |

Columns: `gender`, `measure`, `measure_units`, `age_weeks`, `age_display`, `P3`, `P10`, `P25`, `P50`, `P75`, `P90`, `P97`

The `age_display` column shows gestational age in `weeks+days` format (e.g. `28+3`).
