# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
from __future__ import annotations

import pandas as pd


def read_contracts(path: str) -> pd.DataFrame:
    return pd.read_csv(path)


def read_market(path: str) -> pd.DataFrame:
    return pd.read_csv(path)


def write_report(frame: pd.DataFrame, path: str) -> None:
    frame.to_csv(path, index=False)
