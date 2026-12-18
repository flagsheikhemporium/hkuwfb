# MBS Prepayment Model

Estimate prepayment behavior using CPR/PSA-style metrics and simple rate-sensitivity factors.

## MVP Features
- CPR and SMM estimation from pool history
- Scenario prepayment projection based on rate incentive
- Output table for base/up/down rate paths
- CLI workflow, tests, sample data, and notebook

## Quickstart
1. `poetry install`
2. `poetry run prepaysim run --input data/sample/pool_history.csv --output outputs/prepay_projection.csv`
