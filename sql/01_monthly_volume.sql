
SELECT
    created_month,
    COUNT(*) AS request_count,
    COUNT(*) FILTER (
        WHERE closed_at IS NOT NULL
    ) AS ever_closed
FROM requests
GROUP BY created_month
ORDER BY created_month;

