from __future__ import annotations

import pandas as pd

from .analytics import add_cpr_smm, base_cpr


def project_cpr_scenarios(history: pd.DataFrame) -> pd.DataFrame:
    enriched = add_cpr_smm(history)
    avg_incentive = float(enriched["rate_incentive_bps"].mean())
    cpr0 = base_cpr(history)

    scenarios = pd.DataFrame([
        {"scenario": "rates_down_50", "shock_bps": -50.0},
        {"scenario": "base", "shock_bps": 0.0},
        {"scenario": "rates_up_50", "shock_bps": 50.0},
    ])

    def scenario_cpr(shock_bps: float) -> float:
        adjusted_incentive = avg_incentive - shock_bps
        scale = 1.0 + (adjusted_incentive / 1000.0)
        return float(max(0.0, min(0.8, cpr0 * scale)))

    scenarios["projected_cpr"] = scenarios["shock_bps"].map(scenario_cpr)
    scenarios["projected_smm"] = 1 - (1 - scenarios["projected_cpr"]) ** (1 / 12)
    return scenarios
