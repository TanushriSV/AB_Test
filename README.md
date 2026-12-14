# AB_Test

A small, reproducible A/B testing example that compares binary conversion outcomes for two groups. The script generates a synthetic dataset, summarizes conversion rates, runs a chi-square test of independence, and displays a bar chart.

## Statistical Methodology & Key Metrics

The dataset contains 200 simulated users: 100 assigned to Group A (control) and 100 to Group B (variant). Each user's `Converted` outcome is binary (`1` for a conversion and `0` otherwise). The script seeds NumPy's random number generator so the sample can be reproduced.

Conversion rate is calculated as the mean of `Converted` within each group. The script then builds a group-by-conversion contingency table and applies SciPy's chi-square test of independence. For this 2 × 2 table, SciPy's default continuity correction is used.

- **Null hypothesis (H₀):** Group assignment and conversion outcome are independent; the groups have the same conversion rate.
- **Alternative hypothesis (H₁):** Group assignment and conversion outcome are associated; the conversion rates differ.
- **Significance level:** The script uses `0.05` as its decision threshold.
- **p-value:** If `p < 0.05`, the script rejects the null hypothesis and reports a statistically significant difference. Otherwise, it fails to reject the null hypothesis. A p-value is not the probability that the null hypothesis is true.
- **Reported metrics:** Group sample counts, conversion rates, the chi-square statistic, and the p-value. The script also prints a bar chart of conversion rate by group.

The sample is randomly generated with nominal conversion probabilities of 30% for A and 40% for B; these are data-generation settings, not guaranteed observed rates. This example demonstrates a test and is not a substitute for experiment design, power analysis, or causal interpretation in a production experiment.

## Tech Stack

- Python 3
- pandas: tabular dataset and group summaries
- NumPy: reproducible synthetic data generation
- SciPy: chi-square hypothesis test
- seaborn and Matplotlib: conversion-rate visualization

## Local Installation & Setup

1. Install Python 3.
2. From the project directory, install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Run the script:

   ```bash
   python ab_test.py
   ```

The script prints the dataset preview, group counts, conversion rates, chi-square statistic, and p-value, then opens the conversion-rate chart.