# Retail Sales Analysis

## Business question
How do net revenue, gross profit and returns vary by month, region and category?

## Dataset
The included `data/orders.csv` contains 1,200 deterministically generated synthetic records for 2025. One row per synthetic order, with one product category per order. No company or customer data is used.

## Approach
- Load the CSV into an in-memory SQLite database using Python.
- Run the SQL files in `queries/` and export results to `results/`.
- Validate record counts, identifiers and metric reconciliation with unit tests.

## Findings
West Electronics led the region-category combinations with $37,029.57 in net revenue. Home had the highest return rate at 5.85% (25 of 427 orders).

![Analysis chart](results/chart.svg)

These findings describe simulated data and should not be interpreted as real business performance.

## Metric definitions
Net revenue is quantity × unit price × (1 − discount / 100), excluding returned orders. Gross profit subtracts unit cost × quantity. Input prices and costs are integer US cents. Margin is gross profit divided by net revenue.

## SQL queries
- 01_monthly.sql excludes returns and aggregates revenue and gross profit by month.
- `02_segments.sql` compares region and category combinations.
- `03_returns.sql` measures returned orders as a share of all orders.

## Run locally
Requires Python 3.10 or later. No third-party packages are required.

```bash
python3 analysis.py
python3 visualize.py
python3 -m unittest -v
```

## Files
- `analysis.py` loads the data and exports query results.
- `queries/` contains the SQL analyses.
- `results/` contains reproducible CSV outputs and the chart.
- `test_analysis.py` checks data and metric consistency.
- `visualize.py` renders the chart from the exported CSV.
