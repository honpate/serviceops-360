
SELECT
    agency,
    COUNT(*) AS total_requests,

    COUNT(resolution_hours) AS valid_closed_requests,

    ROUND(AVG(resolution_hours), 1)
        AS average_hours,

    ROUND(MEDIAN(resolution_hours), 1)
        AS median_hours,

    ROUND(QUANTILE_CONT(resolution_hours, 0.9), 1)
        AS p90_hours

FROM requests

GROUP BY agency

ORDER BY total_requests DESC;
