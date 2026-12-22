
import pandas as pd
import os

folder = "data/raw"

for filename in sorted(os.listdir(folder)):
    if filename.endswith(".csv") and not filename.startswith("live_nav"):
        df = pd.read_csv(os.path.join(folder, filename), nrows=5)

        print("\n" + "=" * 60)
        print("DATASET:", filename)
        print("=" * 60)

        for column, dtype in df.dtypes.items():
            print(f"{column}: {dtype}")
