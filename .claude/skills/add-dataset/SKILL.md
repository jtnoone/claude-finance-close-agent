---
name: add-dataset
description: Add a new VarianceReport dataset to data/sample_variances.py following the project's data model pattern
---

Add a new named VarianceReport to `data/sample_variances.py`.

Follow this exact pattern:
- Each line is a `VarianceLine(line_item, budget, actual, region)`
- Wrap lines in `VarianceReport(period, company, industry, lines=[...])`
- Name the export in ALL_CAPS (e.g. `TECHCO_Q1`)
- After adding, verify with: `python -c "from data.sample_variances import <NAME>; print(<NAME>)"`

Ask the user for: company name, period (e.g. Q1 2026), industry, and the variance line items (line_item, budget, actual, region for each).

Reference the existing exports `ACME_Q3` and `RETAIL_Q2` in `data/sample_variances.py` as style guides.
