# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
from __future__ import annotations

import pandas as pd

from .features import add_bid_to_cover_roll, add_tail_bps


def build_auction_report(auctions: pd.DataFrame) -> pd.DataFrame:
    required = {
        "auction_date",
        "tenor",
        "amount_offered_bn",
        "bid_to_cover",
        "stop_out_yield",
        "wi_yield",
        "indirect_pct",
    }
    missing = required - set(auctions.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")

    frame = add_tail_bps(auctions)
    frame = add_bid_to_cover_roll(frame, window=3)
    summary = (
        frame.groupby("tenor", as_index=False)
        .agg(
            auctions=("tenor", "count"),
            avg_bid_to_cover=("bid_to_cover", "mean"),
            latest_bid_to_cover=("bid_to_cover", "last"),
            avg_tail_bps=("tail_bps", "mean"),
            latest_tail_bps=("tail_bps", "last"),
            avg_indirect_pct=("indirect_pct", "mean"),
        )
    )
    return summary.sort_values(["avg_tail_bps", "avg_bid_to_cover"], ascending=[False, True])
