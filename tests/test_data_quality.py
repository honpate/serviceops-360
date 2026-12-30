
import pandas as pd
import duckdb
import pytest
from pathlib import Path

# Project file paths
RAW_FILE = Path(
    "data/raw/311_full_2024_01_01_to_02.csv"
)

CLEAN_FILE = Path(
    "data/processed/requests_clean.parquet"
)

DB_FILE = Path(
    "data/processed/serviceops.duckdb"
)


# Load cleaned data once
@pytest.fixture(scope="module")
def clean_data():
    return pd.read_parquet(CLEAN_FILE)


# Test 1: Required files exist
def test_files_exist():
    assert RAW_FILE.exists()
    assert CLEAN_FILE.exists()
    assert DB_FILE.exists()


# Test 2: Dataset is not empty
def test_dataset_not_empty(clean_data):
    assert len(clean_data) > 0


# Test 3: Request IDs are unique
def test_unique_request_ids(clean_data):
    assert clean_data["unique_key"].is_unique


# Test 4: Request IDs are not missing
def test_no_missing_request_ids(clean_data):
    assert clean_data["unique_key"].notna().all()


# Test 5: No negative closure durations
def test_no_negative_durations(clean_data):
    durations = clean_data[
        "resolution_hours"
    ].dropna()

    assert (durations >= 0).all()


# Test 6: Required columns exist
def test_required_columns(clean_data):
    required_columns = [
        "unique_key",
        "agency",
        "borough",
        "complaint_type",
        "created_at",
        "closed_at",
        "resolution_hours",
        "created_month"
    ]

    for column in required_columns:
        assert column in clean_data.columns


# Test 7: Creation dates are valid
def test_created_dates(clean_data):
    assert clean_data["created_at"].notna().all()


# Test 8: Raw and cleaned counts match
def test_raw_clean_counts(clean_data):
    raw = pd.read_csv(
        RAW_FILE,
        low_memory=False
    )

    expected_rows = raw[
        "unique_key"
    ].nunique()

    assert len(clean_data) == expected_rows


# Test 9: Database row count matches
def test_database_row_count(clean_data):
    con = duckdb.connect(
        str(DB_FILE),
        read_only=True
    )

    try:
        database_rows = con.execute(
            "SELECT COUNT(*) FROM requests"
        ).fetchone()[0]
    finally:
        con.close()

    assert database_rows == len(clean_data)


# Test 10: Reporting period is correct
def test_reporting_period(clean_data):
    start = pd.Timestamp("2024-01-01")
    end = pd.Timestamp("2024-01-03")

    dates = clean_data["created_at"]

    assert (
        (dates >= start) & (dates < end)
    ).all()
