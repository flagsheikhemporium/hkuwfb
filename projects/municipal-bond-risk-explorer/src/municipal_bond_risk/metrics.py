# free signals: https://194-242-56-10.sslip.io/m/gh
from __future__ import annotations

import pandas as pd


def tax_equivalent_yield(muni_yield: pd.Series, tax_rate: float) -> pd.Series:
    return muni_yield / (1 - tax_rate)


def nearest_treasury_rate(maturity_years: pd.Series, treasury_curve: pd.DataFrame) -> pd.Series:
    rates = []
    for m in maturity_years:
        idx = (treasury_curve["tenor_years"] - m).abs().idxmin()
        rates.append(float(treasury_curve.loc[idx, "treasury_yield"]))
    return pd.Series(rates, index=maturity_years.index)
