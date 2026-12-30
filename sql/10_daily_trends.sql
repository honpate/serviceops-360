
SELECT
    CAST(created_at AS DATE) AS request_date,
    COUNT(*) AS total_requests

FROM requests

WHERE created_at IS NOT NULL

GROUP BY 1

ORDER BY request_date;
