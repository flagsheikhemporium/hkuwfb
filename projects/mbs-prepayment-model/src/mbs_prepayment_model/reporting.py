# free signals: https://194-242-56-10.sslip.io/m/gh
from __future__ import annotations

import pandas as pd


def summarize_projection(frame: pd.DataFrame) -> pd.DataFrame:
    return frame.sort_values("projected_cpr", ascending=False)
