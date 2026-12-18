# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
import pandas as pd

from municipal_bond_risk.analytics import build_muni_risk_report


def test_build_muni_risk_report() -> None:
    muni = pd.DataFrame([
        {"cusip": "M1", "issuer": "CityA", "state": "CA", "sector": "General", "maturity_years": 5, "muni_yield": 0.035, "market_value": 1000000},
        {"cusip": "M2", "issuer": "CityB", "state": "NY", "sector": "Transport", "maturity_years": 10, "muni_yield": 0.039, "market_value": 800000},
    ])
    treasury = pd.DataFrame([
        {"tenor_years": 5, "treasury_yield": 0.032},
        {"tenor_years": 10, "treasury_yield": 0.035},
    ])
    report = build_muni_risk_report(muni, treasury)
    assert not report.empty
    assert {"state", "sector", "avg_spread_bps", "weight_pct"}.issubset(report.columns)
