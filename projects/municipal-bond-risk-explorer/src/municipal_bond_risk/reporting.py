# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
from __future__ import annotations

import pandas as pd


def top_concentrations(frame: pd.DataFrame, n: int = 10) -> pd.DataFrame:
    return frame.sort_values("weight_pct", ascending=False).head(n)
