from __future__ import annotations

import pandas as pd


def liability_summary(liabilities: pd.DataFrame) -> dict[str, float]:
    required = {"id", "pv", "duration"}
    missing = required - set(liabilities.columns)
    if missing:
        raise ValueError(f"Missing required liability columns: {sorted(missing)}")
    total_pv = float(liabilities["pv"].sum())
    weighted_duration = float((liabilities["pv"] * liabilities["duration"]).sum() / total_pv)
    return {"liability_pv": total_pv, "liability_duration": weighted_duration}


def asset_duration_stats(assets: pd.DataFrame) -> pd.DataFrame:
    required = {"id", "asset_class", "yield", "duration"}
    missing = required - set(assets.columns)
    if missing:
        raise ValueError(f"Missing required asset columns: {sorted(missing)}")
    return assets.copy()
