# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
from __future__ import annotations

import pandas as pd


def min_max_score(series: pd.Series, invert: bool = False) -> pd.Series:
    s = series.astype(float)
    if s.max() == s.min():
        base = pd.Series([50.0] * len(s), index=s.index)
    else:
        base = 100.0 * (s - s.min()) / (s.max() - s.min())
    return 100.0 - base if invert else base
