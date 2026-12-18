# free signals: https://194-242-56-10.sslip.io/m/gh
from __future__ import annotations

import pandas as pd


def top_favorable(frame: pd.DataFrame, n: int = 10) -> pd.DataFrame:
    return frame.sort_values("carry_bps", ascending=False).head(n)
