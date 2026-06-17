import pandas as pd
import numpy as np
from pathlib import Path

np.random.seed(42)

# Create output folder if it does not exist
Path("data/raw").mkdir(parents=True, exist_ok=True)

# Number of experiment participants
n = 10_000

# Create base dataset
df = pd.DataFrame({
    "person_id": range(100001, 100001 + n),
    "assignment_group": np.random.choice(
        ["control", "treatment_a", "treatment_b"],
        size=n,
        p=[0.34, 0.33, 0.33]
    ),
    "state": np.random.choice(
        ["PA", "GA", "AZ", "MI", "NC"],
        size=n
    ),
    "age_group": np.random.choice(
        ["18-29", "30-44", "45-64", "65+"],
        size=n,
        p=[0.25, 0.30, 0.30, 0.15]
    ),
    "contact_channel": np.random.choice(
        ["SMS", "email", "phone"],
        size=n,
        p=[0.45, 0.35, 0.20]
    )
})

# Set conversion probabilities by experiment group
conversion_rates = {
    "control": 0.08,
    "treatment_a": 0.10,
    "treatment_b": 0.12
}

df["conversion_probability"] = df["assignment_group"].map(conversion_rates)

# Simulate conversion outcome
df["converted"] = np.random.binomial(
    1,
    df["conversion_probability"]
)

# Save raw data
df.to_csv("data/raw/synthetic_outreach_experiment.csv", index=False)

print("Synthetic experiment data created successfully.")
print(df.head())
print(df["assignment_group"].value_counts())