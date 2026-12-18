# Municipal Bond Risk Explorer

Analyze municipal bond spreads, tax-equivalent yields, and sector/geography concentration metrics.

## MVP Features
- Tax-equivalent yield calculation
- Muni spread vs treasury tenor benchmark
- Sector/state concentration summary
- CLI workflow, tests, sample data, and notebook

## Quickstart
1. `poetry install`
2. `poetry run munitool analyze --muni data/sample/muni_bonds.csv --treasury data/sample/treasury_curve.csv --output outputs/muni_risk_report.csv`
