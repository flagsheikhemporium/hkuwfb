# free signals: https://194-242-56-10.sslip.io/m/gh
from dataclasses import dataclass

@dataclass(frozen=True)
class AlertRule:
    rating: str
    threshold_bps: float
