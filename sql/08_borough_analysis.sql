
SELECT
    COALESCE(
        NULLIF(TRIM(borough), ''),
        'UNKNOWN'
    ) AS borough,

    COUNT(*) AS total_requests,

    ROUND(
        100.0 * COUNT(*) /
        SUM(COUNT(*)) OVER (), 2
    ) AS request_percentage,

    ROUND(MEDIAN(resolution_hours), 1)
        AS median_hours

FROM requests

GROUP BY 1

ORDER BY total_requests DESC;
