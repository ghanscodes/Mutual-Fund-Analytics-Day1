# Mutual Fund Analytics — Day 1: Data Ingestion

## Setup
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

## Ingest and inspect all ten CSV files
```bash
python data_ingestion.py
```
Prints shape, dtypes, first five rows, missing-value and duplicate checks; writes reports.

## Fetch live NAV
```bash
python live_nav_fetch.py
```
Fetches HDFC Top 100 Direct (125497), SBI Bluechip (119551), ICICI Bluechip (120503),
Nippon Large Cap (118632), Axis Bluechip (119092), and Kotak Bluechip (120841).
Successful results are saved to `data/raw/`.

## AMFI code note
Use AMFI scheme codes as numeric identifiers / join keys. Do not infer scheme attributes
from digit positions; use `fund_master` for fund house, category, plan, and risk details.

Live API retrieval was attempted during preparation but outbound network/DNS access was
unavailable. Run the fetch script from a network-enabled environment.
