
SELECT
    agency,

    COUNT(*) AS valid_closed_requests,

    COUNT(*) FILTER (
        WHERE resolution_hours <= 24
    ) AS sla_met,

    COUNT(*) FILTER (
        WHERE resolution_hours > 24
    ) AS sla_missed,

    ROUND(
        100.0 * COUNT(*) FILTER (
            WHERE resolution_hours <= 24
        ) / COUNT(*), 2
    ) AS sla_compliance_pct

FROM requests

WHERE resolution_hours IS NOT NULL
  AND resolution_hours >= 0

GROUP BY agency

ORDER BY sla_compliance_pct DESC;
