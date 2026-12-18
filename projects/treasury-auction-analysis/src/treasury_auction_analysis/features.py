# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
from __future__ import annotations

import pandas as pd


def add_tail_bps(frame: pd.DataFrame) -> pd.DataFrame:
    enriched = frame.copy()
    enriched["tail_bps"] = (enriched["stop_out_yield"] - enriched["wi_yield"]) * 10000
    return enriched


def add_bid_to_cover_roll(frame: pd.DataFrame, window: int = 3) -> pd.DataFrame:
    enriched = frame.copy()
    enriched = enriched.sort_values("auction_date")
    enriched["btc_rolling_avg"] = enriched["bid_to_cover"].rolling(window=window, min_periods=1).mean()
    return enriched
