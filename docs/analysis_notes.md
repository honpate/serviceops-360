
## Daily and Hourly Request Trends

- Analyzed service request counts by creation date.
- Identified the busiest request creation hours.
- Hourly values represent the hour stored in
  the dataset, not necessarily my local time.
- The analysis covers January 1-2, 2024 only.
- Two days of data are insufficient to establish
  reliable long-term seasonal patterns.


## Borough and Geographical Analysis

- Analyzed service request volume by borough.
- Calculated each borough's share of total requests.
- Identified the top 3 complaint types per borough.
- Used SQL CTEs, window functions and ranking.
- Missing borough values are retained in the
  overall volume analysis.
- Unknown boroughs and missing complaint types
  are excluded from the hotspot ranking.
- High complaint volume does not necessarily
  indicate worse living conditions.
- Results are not adjusted for population.
- Results cover requests created January 1-2, 2024.



## Agency Performance and SLA

- Practice closure target: 24 hours.
- This is an analytical assumption, not an
  official NYC 311 SLA.
- SLA met: closure duration <= 24 hours.
- SLA missed: closure duration > 24 hours.
- Only valid closure durations are evaluated.
- Open requests are excluded.
- Agencies handle different complaint types.
- Results cover requests created January 1-2, 2024.

# ServiceOps 360 - Analysis Notes

## Reporting Period
January 1-2, 2024.

## Historical Snapshot
January 3, 2024, at 00:00.

## Backlog Definition
Requests created before the snapshot
with missing closure dates or closure
dates after the snapshot.

## Limitations
- The dataset covers only two creation days.
- Requests created before January 1 are excluded.
- Missing closure dates may indicate data issues.
- Recorded statuses reflect the extracted data,
  not necessarily the historical snapshot.
- Historical backlog is an estimate.
- Closure durations are not employee working hours.
- Results do not represent all NYC 311 requests.
