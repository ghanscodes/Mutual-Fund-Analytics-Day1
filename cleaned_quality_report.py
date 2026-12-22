
import pandas as pd
import glob
import os

files = glob.glob("data/processed/*_cleaned.csv")

report = []

for file in files:
    df = pd.read_csv(file)

    report.append({
        "Dataset": os.path.basename(file),
        "Rows": df.shape[0],
        "Columns": df.shape[1],
        "Duplicate Rows": df.duplicated().sum(),
        "Missing Values": df.isnull().sum().sum()
    })

result = pd.DataFrame(report)

os.makedirs("reports", exist_ok=True)
result.to_csv("reports/cleaned_data_quality_report.csv", index=False)

print("CLEANED DATA QUALITY REPORT CREATED")
print(result.to_string(index=False))
print("Saved to: reports/cleaned_data_quality_report.csv")
