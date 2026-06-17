-- Question:
-- What was the conversion rate for each experiment group?

SELECT
    assignment_group,
    COUNT(*) AS participants,
    SUM(converted) AS conversions,
    AVG(converted) * 100 AS conversion_rate
FROM '../data/raw/synthetic_outreach_experiment.csv'
GROUP BY assignment_group
ORDER BY assignment_group;