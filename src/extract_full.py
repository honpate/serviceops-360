
import csv
import io
import json
from pathlib import Path
from datetime import datetime, timezone
import requests

# Official NYC 311 API
URL = "https://data.cityofnewyork.us/resource/erm2-nwe9.csv"

# Our selected reporting period
START = "2024-01-01T00:00:00"
END = "2024-01-03T00:00:00"

FILTER = (
    f"created_date >= '{START}' AND "
    f"created_date < '{END}'"
)

BATCH_SIZE = 1000

# Where to save our files
folder = Path("data/raw")
folder.mkdir(parents=True, exist_ok=True)

output = folder / "311_full_2024_01_01_to_02.csv"
temp = folder / "311_full_download.tmp"

# Ask NYC how many records should exist
count_response = requests.get(
    URL,
    params={
        "$select": "count(*) as total",
        "$where": FILTER
    },
    timeout=90
)
count_response.raise_for_status()

count_data = list(
    csv.DictReader(io.StringIO(count_response.text))
)
expected = int(count_data[0]["total"])

print("Expected records:", expected)

# Download all records in batches
downloaded = 0
offset = 0
header = None

with temp.open("w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    while True:
        response = requests.get(
            URL,
            params={
                "$where": FILTER,
                "$limit": BATCH_SIZE,
                "$offset": offset,
                "$order": "created_date,unique_key"
            },
            timeout=90
        )
        response.raise_for_status()

        reader = csv.reader(io.StringIO(response.text))
        columns = next(reader)
        rows = list(reader)

        if header is None:
            header = columns
            writer.writerow(header)
        elif columns != header:
            raise ValueError("Dataset columns changed during download")

        writer.writerows(rows)

        downloaded += len(rows)
        print("Downloaded so far:", downloaded)

        if len(rows) < BATCH_SIZE:
            break

        offset += BATCH_SIZE

# Verify download completeness
print("Expected records:", expected)
print("Downloaded records:", downloaded)

if downloaded != expected:
    raise ValueError(
        "Record counts do not match. Do not use this extract yet."
    )

# Check uniqueness of the downloaded IDs
with temp.open("r", encoding="utf-8", newline="") as file:
    ids = [row["unique_key"] for row in csv.DictReader(file)]

if len(ids) != len(set(ids)):
    raise ValueError("Duplicate request IDs found in downloaded data")

# Publish only after checks pass
temp.replace(output)

# Save extraction details
metadata = {
    "source": URL,
    "start_inclusive": START,
    "end_exclusive": END,
    "extracted_at_utc": datetime.now(timezone.utc).isoformat(),
    "record_count": downloaded,
    "columns": header
}

metadata_path = folder / "311_extract_metadata.json"
metadata_path.write_text(
    json.dumps(metadata, indent=2),
    encoding="utf-8"
)

print("Verification passed!")
print("Saved file:", output)
print("Metadata saved:", metadata_path)
