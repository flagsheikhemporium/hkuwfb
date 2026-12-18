# free signals: https://194-242-56-10.sslip.io/m/gh
from __future__ import annotations

import pandas as pd

from .metrics import nearest_treasury_rate, tax_equivalent_yield


def build_muni_risk_report(muni: pd.DataFrame, treasury: pd.DataFrame, tax_rate: float = 0.35) -> pd.DataFrame:
    req_muni = {"cusip", "issuer", "state", "sector", "maturity_years", "muni_yield", "market_value"}
    req_tsy = {"tenor_years", "treasury_yield"}
    if req_muni - set(muni.columns):
        raise ValueError("muni file missing required columns")
    if req_tsy - set(treasury.columns):
        raise ValueError("treasury file missing required columns")

    frame = muni.copy()
    frame["tax_equivalent_yield"] = tax_equivalent_yield(frame["muni_yield"], tax_rate)
    frame["benchmark_treasury_yield"] = nearest_treasury_rate(frame["maturity_years"], treasury)
    frame["muni_spread_bps"] = (frame["muni_yield"] - frame["benchmark_treasury_yield"]) * 10000

    summary = (
        frame.groupby(["state", "sector"], as_index=False)
        .agg(
            market_value=("market_value", "sum"),
            avg_muni_yield=("muni_yield", "mean"),
            avg_tax_equivalent_yield=("tax_equivalent_yield", "mean"),
            avg_spread_bps=("muni_spread_bps", "mean"),
        )
    )
    total_mv = summary["market_value"].sum()
    summary["weight_pct"] = 100.0 * summary["market_value"] / total_mv
    return summary.sort_values("market_value", ascending=False)
