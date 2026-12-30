
import duckdb
import matplotlib.pyplot as plt
from pathlib import Path

# Create output folder
output_folder = Path("outputs/charts")
output_folder.mkdir(parents=True, exist_ok=True)

# Connect to DuckDB
con = duckdb.connect(
    "data/processed/serviceops.duckdb",
    read_only=True
)

# CHART 1: Requests by borough

borough_query = Path(
    "sql/08_borough_analysis.sql"
).read_text(encoding="utf-8")

borough_df = con.execute(borough_query).df()

plt.figure(figsize=(10, 6))

plt.bar(
    borough_df["borough"],
    borough_df["total_requests"],
    color="steelblue"
)

plt.title("NYC 311 Requests by Borough")
plt.xlabel("Borough")
plt.ylabel("Total Requests")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()

plt.savefig(
    output_folder / "requests_by_borough.png",
    dpi=300
)

plt.close()

print("Chart 1 saved: requests_by_borough.png")

# CHART 2: Hourly request trends

hourly_query = Path(
    "sql/11_hourly_trends.sql"
).read_text(encoding="utf-8")

hourly_df = con.execute(hourly_query).df()

hourly_df = hourly_df.sort_values("request_hour")

plt.figure(figsize=(10, 6))

plt.plot(
    hourly_df["request_hour"],
    hourly_df["total_requests"],
    marker="o",
    color="seagreen"
)

plt.title("NYC 311 Hourly Request Trends")
plt.xlabel("Hour of Day")
plt.ylabel("Total Requests")
plt.xticks(range(24))
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig(
    output_folder / "hourly_request_trends.png",
    dpi=300
)

plt.close()

print("Chart 2 saved: hourly_request_trends.png")

# Close database connection
con.close()

print("All charts created successfully!")
