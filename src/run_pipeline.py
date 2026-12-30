
import subprocess
import sys
import time
from pathlib import Path

# 1. Locate the main project folder
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# 2. Define pipeline steps
steps = [
    (
        "Data Cleaning",
        ["src/clean.py"]
    ),
    (
        "Data Validation",
        ["src/validate.py"]
    ),
    (
        "Build DuckDB Database",
        ["src/build_database.py"]
    ),
    (
        "Automated Data Quality Tests",
        ["-m", "pytest", "tests", "-v"]
    ),
    (
        "Data Quality Report",
        ["src/quality_report.py"]
    ),
    (
        "Basic Charts",
        ["src/visualize.py"]
    ),
    (
        "Performance Charts",
        ["src/visualize_performance.py"]
    ),
    (
        "Excel Report",
        ["src/export_report.py"]
    )
]

# 3. Start the pipeline
print("=" * 60)
print("SERVICEOPS 360 - AUTOMATED DATA PIPELINE")
print("=" * 60)

start_time = time.perf_counter()

# 4. Run each step automatically
for number, (name, command) in enumerate(steps, start=1):

    print("\n" + "=" * 60, flush=True)
    print(
        f"STEP {number}/{len(steps)}: {name}",
        flush=True
    )
    print("=" * 60, flush=True)

    step_start = time.perf_counter()

    try:
        subprocess.run(
            [sys.executable] + command,
            cwd=PROJECT_ROOT,
            check=True
        )

    except subprocess.CalledProcessError as error:

        print("\nPIPELINE FAILED!")
        print(f"Failed step: {name}")
        print(f"Exit code: {error.returncode}")
        print("Fix the error and rerun the pipeline.")

        sys.exit(1)

    step_time = time.perf_counter() - step_start

    print(
        f"\nSUCCESS: {name} "
        f"({step_time:.2f} seconds)"
    )

# 5. Calculate total execution time
total_time = time.perf_counter() - start_time

# 6. Display final summary
print("\n" + "=" * 60)
print("PIPELINE COMPLETED SUCCESSFULLY!")
print("=" * 60)

print(f"Completed steps: {len(steps)}/{len(steps)}")
print(f"Total execution time: {total_time:.2f} seconds")

print("\nUpdated outputs:")
print("data/processed/requests_clean.parquet")
print("data/processed/serviceops.duckdb")
print("outputs/reports/data_quality_report.csv")
print("outputs/charts/")
print("outputs/reports/serviceops_report.xlsx")

print("\nYour data is ready for business reporting.")
