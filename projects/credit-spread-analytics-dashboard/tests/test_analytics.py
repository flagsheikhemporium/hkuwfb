import pandas as pd

from credit_spread_dashboard.analytics import build_spread_report


def test_build_spread_report_returns_expected_columns() -> None:
    spreads = pd.DataFrame([
        {"date": "2026-01-01", "issuer": "IssuerA", "rating": "BBB", "spread_bps": 150},
        {"date": "2026-01-02", "issuer": "IssuerA", "rating": "BBB", "spread_bps": 155},
        {"date": "2026-01-02", "issuer": "IssuerB", "rating": "A", "spread_bps": 110},
    ])
    benchmark = pd.DataFrame([
        {"date": "2026-01-01", "benchmark_spread_bps": 100},
        {"date": "2026-01-02", "benchmark_spread_bps": 102},
    ])
    alerts = pd.DataFrame([
        {"rating": "BBB", "threshold_bps": 145},
        {"rating": "A", "threshold_bps": 120},
    ])

    report = build_spread_report(spreads, benchmark, alerts)
    assert not report.empty
    assert {"issuer", "rating", "latest_spread_bps", "avg_spread_bps", "avg_rel_value_bps", "alert_flag"}.issubset(report.columns)
