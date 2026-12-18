# Fixed-Income Immunization Engine

Construct asset allocations that target liability present value and duration alignment.

## MVP Features
- Liability present value summary
- Portfolio duration gap estimation
- Rule-based immunization weights
- CLI workflow, tests, sample data, and notebook

## Quickstart
1. `poetry install`
2. `poetry run immunetool optimize --assets data/sample/assets.csv --liabilities data/sample/liabilities.csv --output outputs/immunization_plan.csv`
