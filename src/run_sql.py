
import duckdb
import sys
from pathlib import Path

con = duckdb.connect(
    "data/processed/serviceops.duckdb",
    read_only=True
)

sql_file = sys.argv[1]

query = Path(sql_file).read_text(
    encoding="utf-8"
)

result = con.execute(query).df()

print(result.to_string(index=False))

con.close()
