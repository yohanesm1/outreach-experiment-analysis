# Outreach Experiment Analysis

## Executive Summary

This project analyzes a synthetic outreach A/B test to determine whether two message strategies improved conversion compared with a control group.

Both Treatment A and Treatment B significantly improved conversion compared with control. Treatment B had the highest observed conversion rate, but it did not significantly outperform Treatment A. Based on the results, I recommend using Treatment A as the default strategy when cost or operational complexity matters, while reserving Treatment B for high-priority audiences or follow-up campaigns.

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

## Visual Results

### Conversion Rate by Experiment Group

![Conversion Rate by Experiment Group](outputs/charts/conversion_rate_by_group.png)

### Conversion Rate by Age Group and Experiment Group

![Conversion Rate by Age Group and Experiment Group](outputs/charts/conversion_rate_by_age_group.png)

Treatment B had the highest conversion rate across all age groups, but the size of the lift varied by segment. Treatment A performed similarly to Treatment B among the 30–44 group, which suggests that the shorter message may be sufficient for some audiences.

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

## How to Run This Project

1. Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/outreach-experiment-analysis.git
cd outreach-experiment-analysis

2. Install dependencies:
pip install -r requirements.txt

3. Generate the synthetic dataset:
python src/generate_synthetic_data.py

4. Open the analysis notebook:
jupyter notebook notebooks/02_experiment_analysis.ipynb

5. Run the notebook cells to reproduce the analysis, charts, SQL outputs, statistical tests, and final findings.
Also make sure your `requirements.txt` has everything you used:

```txt
pandas
numpy
matplotlib
jupyter
statsmodels
duckdb