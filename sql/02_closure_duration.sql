
SELECT
    complaint_type,
    COUNT(*) AS closed_n,
    ROUND(MEDIAN(resolution_hours), 1) AS median_hours,
    ROUND(
        QUANTILE_CONT(resolution_hours, 0.9), 1
    ) AS p90_hours

FROM requests

WHERE closed_at IS NOT NULL
  AND resolution_hours >= 0
  AND complaint_type IS NOT NULL

GROUP BY complaint_type

HAVING COUNT(*) >= 50

ORDER BY p90_hours DESC;
