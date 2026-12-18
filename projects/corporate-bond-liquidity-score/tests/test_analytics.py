# free signals: https://194-242-56-10.sslip.io/m/gh
import pandas as pd

from corporate_bond_liquidity.analytics import build_liquidity_scores


def test_build_liquidity_scores() -> None:
    bonds = pd.DataFrame([
        {"cusip": "AAA111", "issuer": "IssuerA", "rating": "A", "volume_mn": 40, "bid_ask_bps": 18, "issue_size_mn": 1200, "age_years": 2.0},
        {"cusip": "BBB222", "issuer": "IssuerB", "rating": "BBB", "volume_mn": 20, "bid_ask_bps": 35, "issue_size_mn": 700, "age_years": 6.0},
    ])
    report = build_liquidity_scores(bonds)
    assert len(report) == 2
    assert {"liquidity_score", "liquidity_tier"}.issubset(report.columns)
