
import pandas as pd
import os

folder = "data/raw"
dictionary = []

for filename in sorted(os.listdir(folder)):
    if filename.endswith(".csv") and not filename.startswith("live_nav"):
        df = pd.read_csv(os.path.join(folder, filename), nrows=5)

        for column, dtype in df.dtypes.items():
            dictionary.append({
                "Dataset": filename,
                "Column": column,
                "Data Type": str(dtype)
            })

result = pd.DataFrame(dictionary)

os.makedirs("reports", exist_ok=True)
result.to_csv("reports/data_dictionary.csv", index=False)

print("DATA DICTIONARY CREATED SUCCESSFULLY")
print("Total columns documented:", len(result))
print("Saved to: reports/data_dictionary.csv")
