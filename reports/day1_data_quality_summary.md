# Day 1 — Data Quality Summary

- All 10 uploaded CSV datasets loaded and inspected.
- No duplicate rows were detected in any dataset.
- Eight datasets have no missing cells.
- `04_monthly_sip_inflows.csv` has 12 missing values in `yoy_growth_pct`; these appear to be unavailable initial comparison periods and are left as null.
- `01_fund_master.csv`: 40 rows × 15 columns.
- `02_nav_history.csv`: 46,000 rows × 3 columns.
- All 40 unique fund-master AMFI codes exist in NAV history; no unmatched codes in either direction.
- All observed AMFI codes are six-digit numeric identifiers; use them as opaque join keys.
- Live NAV API access was blocked by DNS/network restrictions in the preparation environment. Run `live_nav_fetch.py` online.
