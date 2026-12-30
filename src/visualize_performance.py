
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

# =====================================
# CHART 1: Median and P90 closure times
# =====================================

closure_query = Path(
    "sql/02_closure_duration.sql"
).read_text(encoding="utf-8")

closure_df = con.execute(closure_query).df()

closure_df = closure_df.nlargest(
    10, "p90_hours"
)

closure_df = closure_df.sort_values(
    "p90_hours"
)

ax = closure_df.plot(
    x="complaint_type",
    y=["median_hours", "p90_hours"],
    kind="barh",
    figsize=(12, 7),
    color=["steelblue", "darkorange"]
)

ax.set_title("Median and P90 Closure Durations")
ax.set_xlabel("Closure Duration (Hours)")
ax.set_ylabel("Complaint Type")
ax.legend(["Median", "P90"])

plt.tight_layout()

plt.savefig(
    output_folder / "closure_duration.png",
    dpi=300
)

plt.close()

print("Chart 1 saved: closure_duration.png")

# =====================================
# CHART 2: Agency SLA compliance
# =====================================

sla_query = Path(
    "sql/07_sla_compliance.sql"
).read_text(encoding="utf-8")

sla_df = con.execute(sla_query).df()

sla_df = sla_df.sort_values(
    "sla_compliance_pct"
)

plt.figure(figsize=(10, 7))

plt.barh(
    sla_df["agency"].fillna("UNKNOWN"),
    sla_df["sla_compliance_pct"],
    color="seagreen"
)

plt.title("Agency 24-Hour Closure Target Compliance")
plt.xlabel("Compliance Percentage (%)")
plt.ylabel("Agency")
plt.xlim(0, 100)

plt.tight_layout()

plt.savefig(
    output_folder / "agency_sla_compliance.png",
    dpi=300
)

plt.close()

print("Chart 2 saved: agency_sla_compliance.png")

# =====================================
# CHART 3: Open backlog
# =====================================

backlog_query = Path(
    "sql/05_backlog_by_complaint.sql"
).read_text(encoding="utf-8")

backlog_df = con.execute(backlog_query).df()

backlog_df = backlog_df.sort_values(
    "open_requests"
)

plt.figure(figsize=(12, 7))

plt.barh(
    backlog_df["complaint_type"].fillna("UNKNOWN"),
    backlog_df["open_requests"],
    color="indianred"
)

plt.title("Estimated Open Backlog - January 3, 2024")
plt.xlabel("Number of Open Requests")
plt.ylabel("Complaint Type")

plt.tight_layout()

plt.savefig(
    output_folder / "open_backlog.png",
    dpi=300
)

plt.close()

print("Chart 3 saved: open_backlog.png")

# Close database connection
con.close()

print("All performance charts created successfully!")
