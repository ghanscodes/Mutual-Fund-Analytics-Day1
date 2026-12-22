
import pandas as pd
import sqlite3
from pathlib import Path
from sqlalchemy import create_engine, event

# Project paths
BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
SCHEMA_FILE = BASE_DIR / "sql" / "schema.sql"
DB_PATH = BASE_DIR / "bluestock_mf.db"

# Read datasets
fund = pd.read_csv(RAW_DIR / "01_fund_master.csv")
nav = pd.read_csv(PROCESSED_DIR / "02_nav_history_cleaned.csv")
transactions = pd.read_csv(
    PROCESSED_DIR / "08_investor_transactions_cleaned.csv"
)
performance = pd.read_csv(
    PROCESSED_DIR / "07_scheme_performance_cleaned.csv"
)
aum = pd.read_csv(RAW_DIR / "03_aum_by_fund_house.csv")

# Standardise date formats
nav["date"] = pd.to_datetime(nav["date"]).dt.strftime("%Y-%m-%d")
transactions["transaction_date"] = pd.to_datetime(
    transactions["transaction_date"]
).dt.strftime("%Y-%m-%d")
aum["date"] = pd.to_datetime(aum["date"]).dt.strftime("%Y-%m-%d")

# Create date dimension
all_dates = pd.concat([
    nav["date"],
    transactions["transaction_date"],
    aum["date"]
]).dropna().unique()

date_df = pd.DataFrame({"date": all_dates})
date_df["date"] = pd.to_datetime(date_df["date"])
date_df["year"] = date_df["date"].dt.year
date_df["month"] = date_df["date"].dt.month
date_df["day"] = date_df["date"].dt.day
date_df["quarter"] = date_df["date"].dt.quarter
date_df["date"] = date_df["date"].dt.strftime("%Y-%m-%d")

# Select columns defined in schema.sql
performance_columns = [
    "amfi_code", "return_1yr_pct", "return_3yr_pct",
    "return_5yr_pct", "benchmark_3yr_pct", "alpha",
    "beta", "sharpe_ratio", "sortino_ratio",
    "std_dev_ann_pct", "max_drawdown_pct",
    "aum_crore", "expense_ratio_pct"
]
performance = performance[performance_columns]

# Create database using the defined schema
if not SCHEMA_FILE.exists():
    raise FileNotFoundError("schema.sql was not found.")

with sqlite3.connect(DB_PATH) as conn:
    conn.execute("PRAGMA foreign_keys = OFF")

    # Rebuild tables so the declared keys are applied
    conn.executescript("""
    DROP TABLE IF EXISTS fact_transactions;
    DROP TABLE IF EXISTS fact_nav;
    DROP TABLE IF EXISTS fact_performance;
    DROP TABLE IF EXISTS fact_aum;
    DROP TABLE IF EXISTS dim_date;
    DROP TABLE IF EXISTS dim_fund;
    """)

    conn.executescript(SCHEMA_FILE.read_text(encoding="utf-8"))

# Load data into existing schema tables using SQLAlchemy
engine = create_engine(f"sqlite:///{DB_PATH}")

@event.listens_for(engine, "connect")
def enable_foreign_keys(dbapi_connection, connection_record):
    dbapi_connection.execute("PRAGMA foreign_keys=ON")

fund.to_sql("dim_fund", engine, if_exists="append", index=False)
date_df.to_sql("dim_date", engine, if_exists="append", index=False)
nav.to_sql("fact_nav", engine, if_exists="append", index=False)
transactions.to_sql(
    "fact_transactions", engine, if_exists="append", index=False
)
performance.to_sql(
    "fact_performance", engine, if_exists="append", index=False
)
aum.to_sql("fact_aum", engine, if_exists="append", index=False)

# Verify counts and foreign keys
with sqlite3.connect(DB_PATH) as conn:
    conn.execute("PRAGMA foreign_keys=ON")

    print("\nDATABASE LOADED WITH SCHEMA SUCCESSFULLY")

    tables = [
        "dim_fund", "dim_date", "fact_nav",
        "fact_transactions", "fact_performance", "fact_aum"
    ]

    for table in tables:
        count = conn.execute(
            f"SELECT COUNT(*) FROM {table}"
        ).fetchone()[0]
        print(f"{table}: {count} rows")

    errors = conn.execute("PRAGMA foreign_key_check").fetchall()
    print("\nForeign key errors:", errors)

    for table in tables:
        primary_keys = conn.execute(
            f"PRAGMA table_info({table})"
        ).fetchall()
        print(
            f"{table} primary keys:",
            [col[1] for col in primary_keys if col[5] > 0]
        )

engine.dispose()
