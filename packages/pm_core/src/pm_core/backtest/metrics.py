"""Performance metrics used to compare the agent against benchmarks.

Conventions follow Jiang et al. (2017):
- fAPV: final accumulated portfolio value, p_T / p_0.
- Sharpe ratio on per-period simple returns, risk-free rate per period.
- MDD: maximum drawdown of the portfolio value curve, as a positive fraction.
"""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike, NDArray

# Below this, return volatility is treated as zero (floating-point noise).
_ZERO_STD = 1e-12


def _as_values(values: ArrayLike) -> NDArray[np.float64]:
    arr = np.asarray(values, dtype=np.float64)
    if arr.ndim != 1 or arr.size < 2:
        raise ValueError("portfolio values must be a 1-D series with at least 2 points")
    if np.any(arr <= 0):
        raise ValueError("portfolio values must be strictly positive")
    return arr


def fapv(values: ArrayLike) -> float:
    """Final accumulated portfolio value relative to the initial value."""
    arr = _as_values(values)
    return float(arr[-1] / arr[0])


def period_returns(values: ArrayLike) -> NDArray[np.float64]:
    arr = _as_values(values)
    return arr[1:] / arr[:-1] - 1.0


def sharpe_ratio(
    values: ArrayLike, risk_free: float = 0.0, periods_per_year: int | None = None
) -> float:
    """Sharpe ratio of per-period returns; annualised if `periods_per_year` is given."""
    excess = period_returns(values) - risk_free
    std = excess.std(ddof=1)
    if std < _ZERO_STD:
        return 0.0
    ratio = float(excess.mean() / std)
    return ratio * float(np.sqrt(periods_per_year)) if periods_per_year else ratio


def max_drawdown(values: ArrayLike) -> float:
    """Largest peak-to-trough drop of the value curve, in [0, 1)."""
    arr = _as_values(values)
    peaks = np.maximum.accumulate(arr)
    return float(np.max(1.0 - arr / peaks))
