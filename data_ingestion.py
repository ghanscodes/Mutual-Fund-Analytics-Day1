"""Load, profile, and validate the ten mutual-fund CSV datasets."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent
RAW = ROOT / "data" / "raw"
REPORTS = ROOT / "reports"
REPORTS.mkdir(parents=True, exist_ok=True)

def main():
    loaded, summaries = {}, []
    files = sorted(RAW.glob("*.csv"))
    if len(files) != 10:
        print(f"WARNING: expected 10 CSVs; found {len(files)}")
    for path in files:
        df = pd.read_csv(path)
        loaded[path.stem] = df
        print(f"\\n{'='*80}\\n{path.name}")
        print("SHAPE:", df.shape)
        print("\\nDTYPES:\\n", df.dtypes.to_string())
        print("\\nHEAD:\\n", df.head().to_string(index=False))
        nulls = df.isna().sum()
        summary = {"file": path.name, "rows": len(df), "columns": len(df.columns),
                   "duplicate_rows": int(df.duplicated().sum()),
                   "total_missing_cells": int(nulls.sum()),
                   "columns_with_missing": "; ".join(f"{k}:{v}" for k,v in nulls[nulls>0].items())}
        summaries.append(summary)
        print("QUALITY:", summary)

    master, nav = loaded.get("01_fund_master"), loaded.get("02_nav_history")
    if master is not None:
        for col in ["fund_house", "category", "sub_category", "risk_category"]:
            if col in master:
                print(f"\\nUNIQUE {col}:")
                print(sorted(master[col].dropna().astype(str).unique()))
        codes = master["amfi_code"].dropna().astype("int64")
        print("\\nAMFI codes are six-digit numeric identifiers in this dataset.")
        print("Treat codes as opaque join keys; digit positions do not encode reliable attributes.")
    if master is not None and nav is not None:
        master_codes = set(master.amfi_code.dropna().astype("int64"))
        nav_codes = set(nav.amfi_code.dropna().astype("int64"))
        missing, extra = sorted(master_codes-nav_codes), sorted(nav_codes-master_codes)
        print("\\nAMFI VALIDATION")
        print("Fund master:", len(master_codes), "NAV history:", len(nav_codes))
        print("Missing in NAV:", missing, "NAV-only:", extra)
        print("RESULT:", "PASS" if not missing else "FAIL")
        (REPORTS/"amfi_code_validation.txt").write_text(
            f"Fund master unique codes: {len(master_codes)}\\nNAV history unique codes: {len(nav_codes)}\\n"
            f"Master codes missing from NAV: {missing}\\nNAV-only codes: {extra}\\n"
            f"Result: {'PASS' if not missing else 'FAIL'}\\n")
    pd.DataFrame(summaries).to_csv(REPORTS/"data_quality_summary.csv", index=False)

if __name__ == "__main__":
    main()
