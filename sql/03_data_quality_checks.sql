-- Check for duplicate participant IDs

SELECT
    person_id,
    COUNT(*) AS row_count
FROM '../data/raw/synthetic_outreach_experiment.csv'
GROUP BY person_id
HAVING COUNT(*) > 1;