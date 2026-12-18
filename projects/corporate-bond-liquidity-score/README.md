# Corporate Bond Liquidity Score

Compute a transparent liquidity score for corporate bonds using market activity and issue characteristics.

## MVP Features
- Liquidity factor normalization
- Composite score generation (0-100)
- Tier classification (High/Medium/Low)
- CLI workflow, tests, sample data, and notebook

## Quickstart
1. `poetry install`
2. `poetry run liqtool score --input data/sample/bonds.csv --output outputs/liquidity_scores.csv`
