"""Índices de volatilidad implícita (Cboe) publicados en Yahoo por subyacente."""

from __future__ import annotations

VOL_INDEX: dict[str, str] = {
    "SPY": "^VIX",
    "VOO": "^VIX",
    "IVV": "^VIX",
    "^GSPC": "^VIX",
    "^SPX": "^VIX",
    "QQQ": "^VXN",
    "^NDX": "^VXN",
    "DIA": "^VXD",
    "^DJI": "^VXD",
    "AAPL": "^VXAPL",
    "AMZN": "^VXAZN",
    "GOOG": "^VXGOG",
    "GOOGL": "^VXGOG",
    "IBM": "^VXIBM",
    "GS": "^VXGS",
    "GLD": "^GVZ",
    "USO": "^OVX",
    "EEM": "^VXEEM",
    "SLV": "^VXSLV",
    "FXI": "^VXFXI",
    "EWZ": "^VXEWZ",
}


def vol_index_for(ticker: str) -> str | None:
    return VOL_INDEX.get(ticker)


def annualized_ror(ror: float | None, dte: int) -> float | None:
    """ARORC (%): RoR × 365 / DTE."""
    return None if ror is None else ror * 365.0 / max(dte, 1)
