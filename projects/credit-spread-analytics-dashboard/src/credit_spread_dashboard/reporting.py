# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
from __future__ import annotations

import pandas as pd


def top_alerts(frame: pd.DataFrame, limit: int = 10) -> pd.DataFrame:
    if "alert_flag" not in frame.columns:
        return frame.head(limit)
    return frame[frame["alert_flag"] == True].head(limit)
