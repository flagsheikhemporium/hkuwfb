# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
import pandas as pd

from mbs_prepayment_model.analytics import add_cpr_smm
from mbs_prepayment_model.model import project_cpr_scenarios


def test_add_cpr_smm_columns() -> None:
    history = pd.DataFrame([
        {"month": "2026-01", "begin_balance": 1000000, "scheduled_principal": 2000, "actual_principal": 5000, "mortgage_rate": 0.052, "current_rate": 0.047},
        {"month": "2026-02", "begin_balance": 995000, "scheduled_principal": 2100, "actual_principal": 4800, "mortgage_rate": 0.052, "current_rate": 0.046},
    ])
    enriched = add_cpr_smm(history)
    assert {"smm", "cpr", "rate_incentive_bps"}.issubset(enriched.columns)


def test_project_cpr_scenarios_shape() -> None:
    history = pd.DataFrame([
        {"month": "2026-01", "begin_balance": 1000000, "scheduled_principal": 2000, "actual_principal": 5000, "mortgage_rate": 0.052, "current_rate": 0.047},
        {"month": "2026-02", "begin_balance": 995000, "scheduled_principal": 2100, "actual_principal": 4800, "mortgage_rate": 0.052, "current_rate": 0.046},
    ])
    proj = project_cpr_scenarios(history)
    assert len(proj) == 3
    assert "projected_cpr" in proj.columns
