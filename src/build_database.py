
import duckdb
from pathlib import Path

# Create processed folder if it does not exist
Path("data/processed").mkdir(parents=True, exist_ok=True)

# Connect to our database
con = duckdb.connect(
    "data/processed/serviceops.duckdb"
)

# Create the SQL table from cleaned data
con.execute("""
CREATE OR REPLACE TABLE requests AS
SELECT *
FROM read_parquet(
    'data/processed/requests_clean.parquet'
)
""")

# Count records in the SQL table
result = con.execute(
    "SELECT COUNT(*) FROM requests"
).fetchone()[0]

print("DuckDB database created successfully!")
print("Rows loaded into SQL table:", result)

con.close()
