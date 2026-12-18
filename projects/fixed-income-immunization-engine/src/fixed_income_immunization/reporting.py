# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
from __future__ import annotations

import pandas as pd


def allocation_checks(frame: pd.DataFrame) -> dict[str, float]:
    return {
        "total_weight": float(frame["allocation_weight"].sum()),
        "total_amount": float(frame["allocation_amount"].sum()),
    }
