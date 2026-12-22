
import pandas as pd
import sqlite3

# Read monthly SIP dataset
df = pd.read_csv("data/raw/04_monthly_sip_inflows.csv")

# Connect to database
conn = sqlite3.connect("bluestock_mf.db")

# Load dataset into SQLite
df.to_sql(
    "monthly_sip_inflows",
    conn,
    if_exists="replace",
    index=False
)

print("MONTHLY SIP DATA LOADED SUCCESSFULLY")
print("Rows loaded:", len(df))

conn.close()
