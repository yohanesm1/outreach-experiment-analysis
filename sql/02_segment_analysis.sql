-- Question:
-- How did conversion rates vary by age group and treatment assignment?

SELECT
    age_group,
    assignment_group,
    COUNT(*) AS participants,
    SUM(converted) AS conversions,
    AVG(converted) * 100 AS conversion_rate
FROM '../data/raw/synthetic_outreach_experiment.csv'
GROUP BY age_group, assignment_group
ORDER BY age_group, assignment_group;