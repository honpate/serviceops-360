
SELECT
    complaint_type,

    COUNT(*) AS open_requests,

    ROUND(
        AVG(
            EPOCH(
                TIMESTAMP '2024-01-03 00:00:00'
                - created_at
            ) / 3600
        ), 1
    ) AS average_age_hours

FROM requests

WHERE created_at < TIMESTAMP '2024-01-03 00:00:00'

AND (
    closed_at IS NULL
    OR closed_at > TIMESTAMP '2024-01-03 00:00:00'
)

GROUP BY complaint_type

ORDER BY open_requests DESC

LIMIT 10;
