
SELECT
    status,
    COUNT(*) AS total_requests,

    COUNT(*) FILTER (
        WHERE closed_at IS NULL
    ) AS missing_closed_date,

    COUNT(*) FILTER (
        WHERE closed_at IS NOT NULL
    ) AS has_closed_date

FROM requests

GROUP BY status

ORDER BY total_requests DESC;
