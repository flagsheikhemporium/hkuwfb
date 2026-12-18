from __future__ import annotations

import pandas as pd

from .scoring import min_max_score


def build_liquidity_scores(bonds: pd.DataFrame) -> pd.DataFrame:
    required = {"cusip", "issuer", "rating", "volume_mn", "bid_ask_bps", "issue_size_mn", "age_years"}
    missing = required - set(bonds.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")

    frame = bonds.copy()
    frame["volume_score"] = min_max_score(frame["volume_mn"])
    frame["spread_score"] = min_max_score(frame["bid_ask_bps"], invert=True)
    frame["size_score"] = min_max_score(frame["issue_size_mn"])
    frame["age_score"] = min_max_score(frame["age_years"], invert=True)
    frame["liquidity_score"] = (
        0.35 * frame["volume_score"]
        + 0.30 * frame["spread_score"]
        + 0.20 * frame["size_score"]
        + 0.15 * frame["age_score"]
    ).round(2)
    frame["liquidity_tier"] = pd.cut(
        frame["liquidity_score"],
        bins=[-1, 40, 70, 101],
        labels=["Low", "Medium", "High"],
    ).astype(str)
    cols = ["cusip", "issuer", "rating", "liquidity_score", "liquidity_tier"]
    return frame[cols].sort_values("liquidity_score", ascending=False)
