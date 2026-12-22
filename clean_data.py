
import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent
RAW_FILE = BASE_DIR / "data" / "raw" / "02_nav_history.csv"
OUTPUT_DIR = BASE_DIR / "data" / "processed"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load NAV dataset
df = pd.read_csv(RAW_FILE)

print("Original dataset shape:", df.shape)

# Convert date and NAV columns
df["date"] = pd.to_datetime(df["date"], errors="coerce")
df["nav"] = pd.to_numeric(df["nav"], errors="coerce")

# Remove invalid records
df = df.dropna(subset=["amfi_code", "date", "nav"])
df = df[df["nav"] > 0]

# Remove duplicate scheme-date records
df = df.drop_duplicates(subset=["amfi_code", "date"])

# Sort by scheme code and date
df = df.sort_values(["amfi_code", "date"])

# Forward-fill missing NAV values within each scheme
df["nav"] = df.groupby("amfi_code")["nav"].ffill()

# Save cleaned dataset
output_file = OUTPUT_DIR / "02_nav_history_cleaned.csv"
df.to_csv(output_file, index=False)

print("\nNAV CLEANING COMPLETED")
print("Cleaned dataset shape:", df.shape)
print("Duplicate records:", df.duplicated(
    subset=["amfi_code", "date"]).sum())
print("Missing values:\n", df.isnull().sum())
print("Saved to:", output_file)
import pandas as pd

df = pd.read_csv("data/raw/08_investor_transactions.csv")

print("COLUMN NAMES:")
print(df.columns.tolist()) 

# =====================================
# CLEAN INVESTOR TRANSACTIONS
# =====================================

transactions_file = RAW_FILE.parent / "08_investor_transactions.csv"

transactions = pd.read_csv(transactions_file)

print("\nOriginal transaction shape:", transactions.shape)

transactions["transaction_type"] = (
    transactions["transaction_type"].astype(str).str.strip().str.lower()
)

type_mapping = {
    "sip": "SIP",
    "lumpsum": "Lumpsum",
    "redemption": "Redemption"
}

transactions["transaction_type"] = (
    transactions["transaction_type"].map(type_mapping)
)

transactions = transactions.dropna(subset=["transaction_type"])
transactions["transaction_type"] = (
    transactions["transaction_type"].astype(str).str.strip().str.lower()
)

type_mapping = {
    "sip": "SIP",
    "lumpsum": "Lumpsum",
    "redemption": "Redemption"
}

transactions["transaction_type"] = (
    transactions["transaction_type"].map(type_mapping)
)

transactions = transactions.dropna(subset=["transaction_type"])

# Convert date and amount
transactions["transaction_date"] = pd.to_datetime(
    transactions["transaction_date"], errors="coerce"
)

transactions["amount_inr"] = pd.to_numeric(
    transactions["amount_inr"], errors="coerce"
)

# Remove invalid amounts and dates
transactions = transactions.dropna(
    subset=["transaction_date", "amount_inr"]
)

transactions = transactions[transactions["amount_inr"] > 0]

# Standardise KYC status
transactions["kyc_status"] = (
    transactions["kyc_status"].astype(str).str.strip().str.title()
)

# Remove duplicate transactions
transactions = transactions.drop_duplicates()

# Sort transactions
transactions = transactions.sort_values(
    ["investor_id", "transaction_date"]
)

# Save cleaned dataset
transaction_output = OUTPUT_DIR / "08_investor_transactions_cleaned.csv"

transactions.to_csv(transaction_output, index=False)

print("\nTRANSACTION CLEANING COMPLETED")
print("Cleaned shape:", transactions.shape)
print("\nTransaction types:")
print(transactions["transaction_type"].value_counts())
print("\nKYC statuses:")
print(transactions["kyc_status"].value_counts())
print("\nMissing values:")
print(transactions.isnull().sum())
print("\nSaved to:", transaction_output)

# =====================================
# CLEAN SCHEME PERFORMANCE
# =====================================

performance_file = RAW_FILE.parent / "07_scheme_performance.csv"

performance = pd.read_csv(performance_file)

print("\nOriginal performance shape:", performance.shape)

# Columns that must contain numeric values
numeric_columns = [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct",
    "benchmark_3yr_pct",
    "alpha",
    "beta",
    "sharpe_ratio",
    "sortino_ratio",
    "std_dev_ann_pct",
    "max_drawdown_pct",
    "aum_crore",
    "expense_ratio_pct"
]

# Convert numeric columns
for column in numeric_columns:
    performance[column] = pd.to_numeric(
        performance[column], errors="coerce"
    )

# Flag missing or invalid numeric values
invalid_values = performance[numeric_columns].isnull().sum()

print("\nMissing or invalid numeric values:")
print(invalid_values)

# Flag expense ratios outside the required range
expense_anomalies = performance[
    (performance["expense_ratio_pct"] < 0.1) |
    (performance["expense_ratio_pct"] > 2.5)
]

print("\nExpense ratio anomalies:", len(expense_anomalies))
print(expense_anomalies[
    ["scheme_name", "expense_ratio_pct"]
].to_string(index=False))

# Remove exact duplicate records
performance = performance.drop_duplicates()

# Save cleaned dataset
performance_output = OUTPUT_DIR / "07_scheme_performance_cleaned.csv"

performance.to_csv(performance_output, index=False)

print("\nSCHEME PERFORMANCE CLEANING COMPLETED")
print("Cleaned shape:", performance.shape)
print("Saved to:", performance_output)
