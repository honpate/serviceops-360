
import pandas as pd

# 1. Load original and cleaned datasets
raw = pd.read_csv("data/raw/311_full_2024_01_01_to_02.csv", low_memory=False)
clean = pd.read_parquet("data/processed/requests_clean.parquet")

print("=== SERVICEOPS 360 DATA VALIDATION ===")

# 2. Compare row counts
print("\n--- Row Counts ---")
print("Original rows:", len(raw))
print("Cleaned rows:", len(clean))
print("Rows removed:", len(raw) - len(clean))

# 3. Check duplicate IDs
print("\n--- Duplicate IDs ---")
print("Original duplicates:",
      raw["unique_key"].duplicated().sum())

print("Cleaned duplicates:",
      clean["unique_key"].duplicated().sum())

# 4. Check missing or invalid creation dates
print("\n--- Date Checks ---")
print("Missing/invalid created dates:",
      clean["created_at"].isna().sum())

print("Missing/invalid closed dates:",
      clean["closed_at"].isna().sum())

# 5. Check closure durations
print("\n--- Closure Duration Checks ---")
negative = (clean["resolution_hours"] < 0).sum()
print("Negative durations:", negative)

valid = clean["resolution_hours"].notna().sum()
print("Valid closure durations:", valid)

# 6. Check missing business fields
print("\n--- Missing Business Fields ---")
for column in ["agency", "complaint_type", "borough"]:
    print(column, ":", clean[column].isna().sum())

# 7. Confirm the core checks
assert clean["unique_key"].is_unique, "Duplicate IDs found!"
assert negative == 0, "Negative durations found!"
assert len(clean) == raw["unique_key"].nunique(), \
    "Unexpected cleaned row count!"

print("\nCore validation checks passed!")
