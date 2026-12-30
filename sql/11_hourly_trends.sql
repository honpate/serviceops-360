
SELECT
    EXTRACT(HOUR FROM created_at) AS request_hour,
    COUNT(*) AS total_requests

FROM requests

WHERE created_at IS NOT NULL

GROUP BY 1

ORDER BY total_requests DESC;
