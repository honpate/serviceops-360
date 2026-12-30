
import pandas as pd
import numpy as np
from pathlib import Path

# 1. Read our original dataset
raw = pd.read_csv("data/raw/311_full_2024_01_01_to_02.csv",
    low_memory=False
)

print("Original rows:", len(raw))

# 2. Remove duplicate service-request IDs
clean = raw.drop_duplicates(
    subset="unique_key",
    keep="last"
).copy()

print("Rows after removing duplicates:", len(clean))

# 3. Convert dates into datetime format
clean["created_at"] = pd.to_datetime(
    clean["created_date"], errors="coerce"
)

clean["closed_at"] = pd.to_datetime(
    clean["closed_date"], errors="coerce"
)

# 4. Calculate closure duration in hours
clean["resolution_hours"] = (
    (clean["closed_at"] - clean["created_at"])
    .dt.total_seconds() / 3600
)

# 5. Mark negative durations as missing
clean.loc[
    clean["resolution_hours"] < 0,
    "resolution_hours"
] = np.nan

# 6. Create a month column
clean["created_month"] = clean["created_at"].dt.strftime("%Y-%m")

# 7. Save the cleaned dataset
Path("data/processed").mkdir(parents=True, exist_ok=True)

clean.to_parquet(
    "data/processed/requests_clean.parquet",
    index=False
)

print("Cleaning completed successfully!")
print("Cleaned file saved to data/processed/requests_clean.parquet")
