

from pathlib import Path
import requests

# Official NYC 311 dataset API
url = "https://data.cityofnewyork.us/resource/erm2-nwe9.csv"

# Select a small sample for testing
params = {
    "$where": "created_date >= '2024-01-01T00:00:00' AND "
              "created_date < '2024-01-03T00:00:00'",
    "$limit": 1000,
    "$order": "created_date,unique_key"
}

# Download the data
response = requests.get(url, params=params, timeout=90)
response.raise_for_status()

# Create the folder if needed
Path("data/raw").mkdir(parents=True, exist_ok=True)

# Save the CSV file
Path("data/raw/311_smoke.csv").write_bytes(response.content)

print("Downloaded", len(response.content), "bytes")
print("File saved to data/raw/311_smoke.csv")

