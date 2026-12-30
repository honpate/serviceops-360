
import duckdb
import pandas as pd
from pathlib import Path

# Create report folder
output_folder = Path("outputs/reports")
output_folder.mkdir(parents=True, exist_ok=True)

# Connect to database
con = duckdb.connect(
    "data/processed/serviceops.duckdb",
    read_only=True
)

# Create executive KPI summary
kpi_query = """
SELECT
    COUNT(*) AS total_requests,

    COUNT(resolution_hours)
        AS valid_closed_requests,

    COUNT(*) FILTER (
        WHERE closed_at IS NULL
    ) AS missing_closure_dates,

    ROUND(MEDIAN(resolution_hours), 1)
        AS median_closure_hours,

    ROUND(QUANTILE_CONT(resolution_hours, 0.9), 1)
        AS p90_closure_hours,

    ROUND(
        100.0 * COUNT(*) FILTER (
            WHERE resolution_hours <= 24
        ) / NULLIF(COUNT(resolution_hours), 0),
        2
    ) AS sla_compliance_pct

FROM requests;
"""

kpi_df = con.execute(kpi_query).df()

# SQL files to export
reports = {
    "Monthly Volume": "01_monthly_volume.sql",
    "Closure Duration": "02_closure_duration.sql",
    "Status Check": "04_status_check.sql",
    "Open Backlog": "05_backlog_by_complaint.sql",
    "Agency Performance": "06_agency_performance.sql",
    "SLA Compliance": "07_sla_compliance.sql",
    "Borough Analysis": "08_borough_analysis.sql",
    "Borough Hotspots": "09_borough_hotspots.sql",
    "Daily Trends": "10_daily_trends.sql",
    "Hourly Trends": "11_hourly_trends.sql"
}

# Excel output path
output_file = output_folder / "serviceops_report.xlsx"

# Create Excel workbook
with pd.ExcelWriter(
    output_file,
    engine="xlsxwriter"
) as writer:

    # Export executive summary
    kpi_df.T.reset_index().set_axis(
        ["Metric", "Value"], axis=1
    ).to_excel(
        writer,
        sheet_name="KPI Summary",
        index=False
    )

    # Export SQL reports
    for sheet_name, sql_file in reports.items():

        query = Path(
            "sql", sql_file
        ).read_text(encoding="utf-8")

        df = con.execute(query).df()

        df.to_excel(
            writer,
            sheet_name=sheet_name,
            index=False
        )

        print(f"Exported: {sheet_name}")

    # Add reporting notes
    notes = pd.DataFrame({
        "Reporting Notes": [
            "Requests created January 1-2, 2024.",
            "24-hour target is a practice assumption.",
            "SLA excludes invalid or missing durations.",
            "Backlog is estimated as of January 3, 2024.",
            "Backlog sheet shows the top 10 categories.",
            "Missing closure dates do not prove open status.",
            "Results do not represent all NYC 311 requests."
        ]
    })

    notes.to_excel(
        writer,
        sheet_name="Reporting Notes",
        index=False
    )

    # Format Excel worksheets
    for sheet_name, worksheet in writer.sheets.items():

        worksheet.freeze_panes(1, 0)
        worksheet.set_column(0, 0, 35)
        worksheet.set_column(1, 10, 24)

        if sheet_name == "Reporting Notes":
            worksheet.set_column(0, 0, 80)

# Close database
con.close()

# Display results
print("\n=== EXECUTIVE KPI SUMMARY ===")
print(kpi_df.T.to_string(header=False))

print("\nExcel report created successfully!")
print(f"Saved to: {output_file}")
