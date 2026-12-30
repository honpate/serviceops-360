
WITH open_requests AS (
    SELECT
        unique_key,
        complaint_type,
        created_at,
        closed_at,

        DATE_DIFF(
            'hour',
            created_at,
            TIMESTAMP '2024-01-03 00:00:00'
        ) AS open_age_hours

    FROM requests

    WHERE created_at < TIMESTAMP '2024-01-03 00:00:00'
      AND (
          closed_at IS NULL
          OR closed_at >= TIMESTAMP '2024-01-03 00:00:00'
      )
)

SELECT
    COUNT(*) AS open_requests,

    ROUND(AVG(open_age_hours), 1)
        AS average_open_age_hours,

    COUNT(*) FILTER (
        WHERE open_age_hours > 168
    ) AS older_than_7_days

FROM open_requests;
