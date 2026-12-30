
WITH complaint_counts AS (

    SELECT
        borough,
        complaint_type,
        COUNT(*) AS total_requests

    FROM requests

    WHERE borough IN (
        'BROOKLYN',
        'QUEENS',
        'MANHATTAN',
        'BRONX',
        'STATEN ISLAND'
    )
    AND complaint_type IS NOT NULL

    GROUP BY borough, complaint_type
),

ranked_complaints AS (

    SELECT
        borough,
        complaint_type,
        total_requests,

        ROUND(
            100.0 * total_requests /
            SUM(total_requests) OVER (
                PARTITION BY borough
            ), 2
        ) AS borough_percentage,

        ROW_NUMBER() OVER (
            PARTITION BY borough
            ORDER BY total_requests DESC,
                     complaint_type
        ) AS complaint_rank

    FROM complaint_counts
)

SELECT *
FROM ranked_complaints

WHERE complaint_rank <= 3

ORDER BY borough, complaint_rank;
