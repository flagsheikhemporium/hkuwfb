# Credit Spread Analytics Dashboard

Fixed-income analytics project for tracking credit spread trends, relative value, and alert conditions for portfolio visibility.

## MVP Features
- Spread trend summary by issuer and rating
- Relative value metric vs benchmark spread
- Simple alert flags for threshold breaches
- CLI workflow + sample data + tests + notebook

## Quickstart
1. `poetry install`
2. `poetry run spreadtool analyze --spreads data/sample/spreads.csv --benchmark data/sample/benchmark.csv --alerts data/sample/alerts_config.csv --output outputs/spread_report.csv`

## Personal Goal
Showcase market analytics, data processing, and automation in a recruiter-friendly repo.
