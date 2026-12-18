# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
import pandas as pd

from treasury_auction_analysis.analytics import build_auction_report


def test_build_auction_report_columns() -> None:
    auctions = pd.DataFrame([
        {"auction_date": "2026-01-05", "tenor": "2Y", "amount_offered_bn": 60, "bid_to_cover": 2.6, "stop_out_yield": 0.0412, "wi_yield": 0.0410, "indirect_pct": 68.0},
        {"auction_date": "2026-02-05", "tenor": "2Y", "amount_offered_bn": 60, "bid_to_cover": 2.5, "stop_out_yield": 0.0418, "wi_yield": 0.0415, "indirect_pct": 66.0},
        {"auction_date": "2026-01-10", "tenor": "10Y", "amount_offered_bn": 42, "bid_to_cover": 2.3, "stop_out_yield": 0.0435, "wi_yield": 0.0430, "indirect_pct": 62.0},
    ])
    report = build_auction_report(auctions)
    assert not report.empty
    assert {"tenor", "avg_bid_to_cover", "avg_tail_bps", "avg_indirect_pct"}.issubset(report.columns)
