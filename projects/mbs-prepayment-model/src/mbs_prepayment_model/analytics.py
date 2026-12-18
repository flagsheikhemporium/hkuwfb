# free signals: https://194-242-56-10.sslip.io/m/gh
from __future__ import annotations

import numpy as np
import pandas as pd


def add_cpr_smm(frame: pd.DataFrame) -> pd.DataFrame:
    required = {"month", "begin_balance", "scheduled_principal", "actual_principal", "mortgage_rate", "current_rate"}
    missing = required - set(frame.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")

    out = frame.copy()
    unscheduled = (out["actual_principal"] - out["scheduled_principal"]).clip(lower=0.0)
    remaining_after_sched = (out["begin_balance"] - out["scheduled_principal"]).clip(lower=1.0)
    out["smm"] = (unscheduled / remaining_after_sched).clip(lower=0.0, upper=1.0)
    out["cpr"] = 1 - (1 - out["smm"]) ** 12
    out["rate_incentive_bps"] = (out["mortgage_rate"] - out["current_rate"]) * 10000
    return out


def base_cpr(frame: pd.DataFrame) -> float:
    enriched = add_cpr_smm(frame)
    return float(enriched["cpr"].mean())
