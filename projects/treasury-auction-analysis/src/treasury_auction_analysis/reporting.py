# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
from __future__ import annotations

import pandas as pd


def top_tail_risk(frame: pd.DataFrame, top_n: int = 5) -> pd.DataFrame:
    return frame.sort_values("avg_tail_bps", ascending=False).head(top_n)
