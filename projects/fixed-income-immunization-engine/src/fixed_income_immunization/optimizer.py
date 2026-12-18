# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
from __future__ import annotations

import pandas as pd

from .analytics import liability_summary


def build_immunization_plan(assets: pd.DataFrame, liabilities: pd.DataFrame) -> pd.DataFrame:
    summary = liability_summary(liabilities)
    total_liability_pv = summary["liability_pv"]
    target_duration = summary["liability_duration"]

    frame = assets.copy()
    frame["duration_gap"] = (frame["duration"] - target_duration).abs()
    inv_gap = 1 / (frame["duration_gap"] + 1e-6)
    frame["raw_weight"] = inv_gap / inv_gap.sum()
    frame["allocation_amount"] = (frame["raw_weight"] * total_liability_pv).round(2)
    frame["allocation_weight"] = frame["raw_weight"].round(6)
    cols = ["id", "asset_class", "yield", "duration", "allocation_weight", "allocation_amount"]
    return frame[cols].sort_values("allocation_weight", ascending=False)
