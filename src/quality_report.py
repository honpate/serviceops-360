
import pandas as pd
from pathlib import Path

# Read original and cleaned data
raw = pd.read_csv("data/raw/311_full_2024_01_01_to_02.csv", low_memory=False)
clean = pd.read_parquet("data/processed/requests_clean.parquet")

# Convert original dates
created = pd.to_datetime(raw["created_date"], errors="coerce")
closed = pd.to_datetime(raw["closed_date"], errors="coerce")

# Calculate original closure durations
duration = (closed - created).dt.total_seconds() / 3600

# Build the data-quality summary
report = pd.DataFrame({
    "Metric": [
        "Original rows",
        "Cleaned rows",
        "Rows removed",
        "Original duplicate IDs",
        "Cleaned duplicate IDs",
        "Original negative durations",
        "Missing original created dates",
        "Missing original closed dates",
        "Unusable parsed created dates",
        "Unusable parsed closed dates",
        "Missing cleaned agency",
        "Missing cleaned complaint type",
        "Missing cleaned borough",
    ],
    "Count": [
        len(raw),
        len(clean),
        len(raw) - len(clean),
        raw["unique_key"].duplicated().sum(),
        clean["unique_key"].duplicated().sum(),
        (duration < 0).sum(),
        raw["created_date"].isna().sum(),
        raw["closed_date"].isna().sum(),
        created.isna().sum(),
        closed.isna().sum(),
        clean["agency"].isna().sum(),
        clean["complaint_type"].isna().sum(),
        clean["borough"].isna().sum(),
    ]
})

# Create report folder
Path("outputs/reports").mkdir(
    parents=True, exist_ok=True
)

# Save report as CSV
report.to_csv(
    "outputs/reports/data_quality_report.csv",
    index=False
)

print(report.to_string(index=False))
print("\nData quality report saved successfully!")
