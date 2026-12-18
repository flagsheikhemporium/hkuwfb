# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
import pandas as pd

from fixed_income_immunization.analytics import liability_summary
from fixed_income_immunization.optimizer import build_immunization_plan


def test_liability_summary() -> None:
    liabilities = pd.DataFrame([
        {"id": "L1", "pv": 1000000, "duration": 4.5},
        {"id": "L2", "pv": 500000, "duration": 7.0},
    ])
    summary = liability_summary(liabilities)
    assert summary["liability_pv"] == 1500000
    assert summary["liability_duration"] > 0


def test_build_immunization_plan() -> None:
    assets = pd.DataFrame([
        {"id": "A1", "asset_class": "UST", "yield": 0.04, "duration": 4.6},
        {"id": "A2", "asset_class": "Corp", "yield": 0.05, "duration": 6.8},
    ])
    liabilities = pd.DataFrame([
        {"id": "L1", "pv": 1000000, "duration": 4.5},
        {"id": "L2", "pv": 500000, "duration": 7.0},
    ])
    plan = build_immunization_plan(assets, liabilities)
    assert len(plan) == 2
    assert "allocation_weight" in plan.columns
