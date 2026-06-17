# Outreach Experiment Analysis

## Summary

This project analyzes a synthetic outreach A/B test to evaluate whether two message strategies improved conversion compared with a control group.

The project demonstrates experiment design, Python analysis, SQL analysis, statistical testing, segment analysis, visualization, and stakeholder recommendations.

## Research Question

Did Treatment A or Treatment B increase conversion compared with the control group?

## Experiment Design

Participants were randomly assigned to one of three groups:

- Control: standard outreach
- Treatment A: short informational message
- Treatment B: personalized message with a stronger call to action

## Primary Metric

- Conversion rate

## Tools Used

- Python
- pandas
- SQL
- DuckDB
- statsmodels
- matplotlib
- Jupyter Notebook

## Key Findings

- Control converted at approximately 7.8%.
- Treatment A converted at approximately 11.1%.
- Treatment B converted at approximately 12.2%.
- Treatment A significantly outperformed the control group.
- Treatment B significantly outperformed the control group.
- Treatment B had the highest observed conversion rate, but it did not significantly outperform Treatment A.
- Segment analysis showed that treatment effects varied by age group.

## Statistical Results

| Comparison | Result | Interpretation |
|---|---|---|
| Treatment A vs Control | Significant | Treatment A improved conversion |
| Treatment B vs Control | Significant | Treatment B improved conversion |
| Treatment B vs Treatment A | Not significant | Treatment B was not meaningfully better than Treatment A |

## Recommendation

Both Treatment A and Treatment B improved conversion compared with the control group.

Because Treatment B had the highest observed conversion rate, it may be worth using for high-priority audiences or follow-up campaigns. However, because Treatment B did not significantly outperform Treatment A, I would recommend using Treatment A as the default strategy if cost, staff time, or operational complexity are important constraints.

## Project Structure

```text
outreach-experiment-analysis/
  data/
    raw/
    processed/
  notebooks/
    02_experiment_analysis.ipynb
  outputs/
    charts/
    final_memo.md
  sql/
    01_experiment_summary.sql
    02_segment_analysis.sql
    03_data_quality_checks.sql
  src/
    generate_synthetic_data.py
  README.md
  requirements.txt