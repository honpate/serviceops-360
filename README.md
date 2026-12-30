
# ServiceOps 360

## NYC 311 Operational Performance Analytics

An end-to-end data analytics project that transforms
NYC 311 service request data into actionable operational
insights using Python, SQL, DuckDB, Excel and Streamlit.

## 1. Business Objective

The objective of this project is to help operational
managers understand service request demand, closure
performance, geographical hotspots and outstanding
workload.

The analysis addresses the following business questions:

- Which boroughs generate the most service requests?
- Which complaint types occur most frequently?
- How long do service requests take to close?
- Which agencies meet a practice 24-hour closure target?
- Where is historical backlog concentrated?
- How old are outstanding service requests?

## 2. Dataset

Source: NYC Open Data - 311 Service Requests

API:
https://data.cityofnewyork.us/resource/erm2-nwe9.csv

Reporting period: January 1-2, 2024

- Raw records: 16,786
- Cleaned records: 16,786
- Duplicate records removed: 0
- Recorded closure dates: 16,639
- Missing closure dates: 147

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data processing and automation |
| Pandas | Data cleaning and analysis |
| NumPy | Numerical operations |
| SQL | Business analysis |
| DuckDB | Analytical database |
| Parquet | Efficient data storage |
| Matplotlib | Static visualizations |
| Plotly | Interactive visualizations |
| Streamlit | Interactive dashboard |
| Excel | Business reporting |
| Pytest | Automated data quality testing |
| Git and GitHub | Version control and documentation |

## 4. Data Pipeline

Raw NYC 311 Data
    -> Data Cleaning
    -> Data Validation
    -> Parquet Storage
    -> DuckDB Database
    -> Automated Quality Testing
    -> SQL Analysis
    -> Charts and Excel Reporting
    -> Streamlit Dashboard

The reporting pipeline contains eight automated steps
and ten automated data quality tests.

## 5. Executive KPI Summary

| KPI | Result |
|---|---:|
| Total Service Requests | 16,786 |
| Median Closure Duration | 8.1 hours |
| P90 Closure Duration | 482.3 hours |
| 24-Hour Target Compliance | 63.42% |
| Estimated Historical Backlog | 7,271 |
| Estimated Backlog Percentage | 43.32% |

## 6. Key Business Findings

- Brooklyn generated the highest request volume.
- Illegal Parking was the most frequent complaint type.
- Median closure duration was 8.1 hours.
- P90 closure duration was approximately 20.1 days.
- 63.42% of valid closures met the practice 24-hour target.
- Approximately 43.32% of requests were estimated to
  remain outstanding at the historical snapshot.

## 7. Business Recommendations

- Investigate complaint types with high P90 closure times.
- Prioritize investigation of older outstanding requests.
- Review staffing and workload allocation in high-volume
  boroughs.
- Monitor agency performance alongside complaint complexity.
- Expand the reporting period to support more reliable
  operational comparisons.

## 8. Dashboard Features

The interactive Streamlit dashboard includes:

- Executive KPI cards
- Borough filters
- Agency filters
- Complaint type filters
- Date range filters
- Geographical demand analysis
- Hourly request trends
- Agency target compliance
- Median and P90 closure comparisons
- Historical backlog analysis
- Backlog age distribution
- Agency performance scorecard
- Downloadable CSV reports

## 9. Project Structure

    serviceops-360/
    |-- data/
    |   |-- raw/
    |   |-- processed/
    |-- docs/
    |-- notebooks/
    |-- outputs/
    |   |-- charts/
    |   |-- reports/
    |-- sql/
    |-- src/
    |-- tests/
    |-- app.py
    |-- requirements.txt
    |-- README.md
    |-- .gitignore

Data and generated output folders may be absent from
a fresh GitHub clone until the pipeline is executed.

## 10. How to Run the Project

Clone or download the repository and open the project
folder in VS Code.

Create a Python virtual environment:

    python -m venv .venv

Activate the environment on Windows PowerShell:

    .\.venv\Scripts\Activate.ps1

Install dependencies:

    python -m pip install -r requirements.txt

Download the historical dataset:

    python src/extract_full.py

Run the automated reporting pipeline:

    python src/run_pipeline.py

Run automated tests separately:

    python -m pytest tests -v

Launch the interactive dashboard:

    python -m streamlit run app.py

Open the Local URL displayed in the terminal.

## 11. Data Quality

The project includes ten automated tests covering:

- Required file availability
- Non-empty datasets
- Unique request identifiers
- Missing request identifiers
- Negative closure durations
- Required columns
- Valid creation dates
- Raw and cleaned record reconciliation
- DuckDB record reconciliation
- Reporting period validation

All ten tests passed during project development.

## 12. Reporting Limitations

- The dataset covers only January 1-2, 2024.
- The 24-hour closure target is an analytical practice
  assumption, not an official NYC 311 SLA.
- Closure durations represent elapsed time, not employee
  working hours.
- Closure metrics exclude invalid or missing durations.
- Historical backlog is estimated at January 3, 2024,
  00:00.
- Requests created before January 1 are excluded.
- Recorded statuses may reflect the extraction date rather
  than the historical snapshot.
- Agencies handle different types of complaints.
- Source data may change when downloaded again.
- Results should not be generalized to all NYC 311 activity.

## 13. Project Skills Demonstrated

- Data extraction and API integration
- Exploratory data analysis
- Data cleaning and transformation
- SQL analytical queries
- Business KPI development
- Data visualization
- Interactive dashboard development
- Automated data quality testing
- Data pipeline automation
- Business communication and reporting

## 14. Author

Honey Patel

Data Analyst Portfolio Project

ServiceOps 360


## 15. Dashboard Screenshots

### Executive Dashboard

![Executive Dashboard](docs/screenshots/01_executive_dashboard.png)

### Hourly Service Request Demand

![Hourly Demand](docs/screenshots/02_hourly_demand.png)

### Agency Performance Scorecard

![Agency Scorecard](docs/screenshots/03_agency_scorecard.png)

### Closure Duration Performance

![Closure Performance](docs/screenshots/04_closure_performance.png)

### Historical Backlog Analysis

![Backlog Analysis](docs/screenshots/05_backlog_analysis.png)

### Backlog Age Distribution

![Backlog Age](docs/screenshots/06_backlog_age.png)

### Detailed Operational Performance

![Detailed Performance](docs/screenshots/07_detailed_performance.png)
