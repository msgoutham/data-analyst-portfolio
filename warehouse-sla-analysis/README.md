# Warehouse SLA Analysis

## Business question
Which warehouses and service priorities have the most dispatch SLA breaches?

## Dataset
The included `data/shipments.csv` contains 1,500 deterministically generated synthetic records for 2025. One row per synthetic shipment, with dispatch duration and target in hours. No company or customer data is used.

## Approach
- Load the CSV into an in-memory SQLite database using Python.
- Run the SQL files in `queries/` and export results to `results/`.
- Validate record counts, identifiers and metric reconciliation with unit tests.

## Findings
East had the lowest on-time rate at 50.93% (247 of 485 shipments). Its 238 breaches split into 122 Express and 116 Standard shipments.

![Analysis chart](results/chart.svg)

These findings describe simulated data and should not be interpreted as real business performance.

## Metric definitions
A shipment is on time when dispatch hours are less than or equal to its SLA hours. The SLA rate is on-time shipments divided by all shipments. Average overdue hours in the monthly query includes zero for on-time shipments.

## SQL queries
- `01_warehouse.sql` calculates on-time rates and mean dispatch time.
- `02_priority.sql` compares monthly performance by priority.
- `03_breaches.sql` isolates late shipments and their mean delay.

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
