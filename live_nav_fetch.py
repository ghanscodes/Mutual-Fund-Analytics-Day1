"""Fetch current NAV histories from MFAPI; run on an internet-connected machine."""
from pathlib import Path
import time
import requests
import pandas as pd

ROOT = Path(__file__).resolve().parent
RAW, REPORTS = ROOT/"data"/"raw", ROOT/"reports"
RAW.mkdir(parents=True, exist_ok=True)
REPORTS.mkdir(parents=True, exist_ok=True)
SCHEMES = {
    125497: "HDFC_Top_100_Direct",
    119551: "SBI_Bluechip",
    120503: "ICICI_Bluechip",
    118632: "Nippon_Large_Cap",
    119092: "Axis_Bluechip",
    120841: "Kotak_Bluechip",
}
def fetch(session, code, label):
    response = session.get(f"https://api.mfapi.in/mf/{code}", timeout=30)
    response.raise_for_status()
    payload = response.json()
    rows = payload.get("data", [])
    if not rows:
        raise ValueError("API returned no NAV rows")
    df = pd.DataFrame(rows)
    if not {"date", "nav"}.issubset(df.columns):
        raise ValueError(f"Unexpected response columns: {df.columns.tolist()}")
    df["amfi_code"] = code
    df["scheme_name_api"] = payload.get("meta", {}).get("scheme_name", label)
    df["date"] = pd.to_datetime(df["date"], format="%d-%m-%Y", errors="coerce")
    df["nav"] = pd.to_numeric(df["nav"], errors="coerce")
    df = df.dropna(subset=["date", "nav"])
    df.to_csv(RAW/f"live_nav_{code}_{label}.csv", index=False)
    return df
def main():
    successes, failures = [], []
    with requests.Session() as session:
        session.headers["User-Agent"] = "mutual-fund-analytics-day1/1.0"
        for code, label in SCHEMES.items():
            try:
                df = fetch(session, code, label)
                successes.append(df)
                print(f"{code}: saved {len(df)} NAV rows")
            except Exception as exc:
                failures.append({"amfi_code": code, "scheme": label, "error": str(exc)})
                print(f"{code}: FAILED — {exc}")
            time.sleep(0.25)
    if successes:
        pd.concat(successes, ignore_index=True).to_csv(RAW/"live_nav_all_schemes.csv", index=False)
    pd.DataFrame(failures, columns=["amfi_code","scheme","error"]).to_csv(REPORTS/"live_nav_fetch_errors.csv", index=False)
    print(f"Fetched {len(successes)} of {len(SCHEMES)} schemes.")
if __name__ == "__main__":
    main()
