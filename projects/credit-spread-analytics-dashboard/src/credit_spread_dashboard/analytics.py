# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
from __future__ import annotations

import pandas as pd


def build_spread_report(
    spreads: pd.DataFrame, benchmark: pd.DataFrame, alerts: pd.DataFrame
) -> pd.DataFrame:
    required_spreads = {"date", "issuer", "rating", "spread_bps"}
    required_benchmark = {"date", "benchmark_spread_bps"}
    required_alerts = {"rating", "threshold_bps"}
    if required_spreads - set(spreads.columns):
        raise ValueError("spreads.csv missing required columns")
    if required_benchmark - set(benchmark.columns):
        raise ValueError("benchmark.csv missing required columns")
    if required_alerts - set(alerts.columns):
        raise ValueError("alerts_config.csv missing required columns")

    merged = spreads.merge(benchmark, on="date", how="left")
    merged = merged.merge(alerts, on="rating", how="left")
    merged["rel_value_bps"] = merged["spread_bps"] - merged["benchmark_spread_bps"]
    merged["alert"] = merged["spread_bps"] >= merged["threshold_bps"]

    summary = (
        merged.groupby(["issuer", "rating"], as_index=False)
        .agg(
            latest_spread_bps=("spread_bps", "last"),
            avg_spread_bps=("spread_bps", "mean"),
            avg_rel_value_bps=("rel_value_bps", "mean"),
            alert_flag=("alert", "max"),
        )
    )
    return summary.sort_values(["alert_flag", "avg_rel_value_bps"], ascending=[False, False])
