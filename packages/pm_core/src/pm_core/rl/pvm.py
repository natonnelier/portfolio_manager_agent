"""Portfolio-Vector Memory (PVM) and transaction remainder factor mu_t.

The PVM stores the portfolio weights chosen at each period so that OSBL mini-batches
can be trained in parallel: the network reads w_{t-1} from memory instead of
recomputing it sequentially (Jiang et al. 2017, section 5.3).
"""

from __future__ import annotations

import numpy as np
from numpy.typing import NDArray

FloatArray = NDArray[np.float64]


class PortfolioVectorMemory:
    """Weights per period, shape (periods, assets + 1), cash at index 0.

    Initialised to an all-cash portfolio, as in the paper.
    """

    def __init__(self, n_periods: int, n_assets: int) -> None:
        if n_periods <= 0 or n_assets <= 0:
            raise ValueError("n_periods and n_assets must be positive")
        self._memory = np.zeros((n_periods, n_assets + 1), dtype=np.float64)
        self._memory[:, 0] = 1.0

    @property
    def shape(self) -> tuple[int, int]:
        rows, cols = self._memory.shape
        return rows, cols

    def read(self, indices: NDArray[np.int64]) -> FloatArray:
        """Return w_{t-1} for each period index t in `indices`."""
        return self._memory[np.asarray(indices) - 1].copy()

    def write(self, indices: NDArray[np.int64], weights: FloatArray) -> None:
        weights = np.asarray(weights, dtype=np.float64)
        if weights.shape != (len(indices), self._memory.shape[1]):
            raise ValueError(f"expected weights of shape {(len(indices), self._memory.shape[1])}")
        self._memory[np.asarray(indices)] = weights


def drifted_weights(prev_weights: FloatArray, price_relatives: FloatArray) -> FloatArray:
    """w'_t: weights after prices move by y_t, before rebalancing."""
    grown = prev_weights * price_relatives
    return grown / grown.sum(axis=-1, keepdims=True)


def transaction_remainder(
    drifted: FloatArray,
    target: FloatArray,
    commission_rate: float,
    n_iter: int = 20,
) -> float:
    """mu_t: fraction of portfolio value left after paying commissions.

    Fixed-point iteration from Jiang et al. (2017), eq. 14, with equal buy and sell
    commission rates. Converges quickly; `n_iter` iterations are plenty for c <= 1%.
    """
    c = commission_rate
    mu = c * np.abs(drifted[1:] - target[1:]).sum()
    for _ in range(n_iter):
        sells = np.maximum(drifted[1:] - mu * target[1:], 0.0).sum()
        mu = (1.0 - c * drifted[0] - (2 * c - c * c) * sells) / (1.0 - c * target[0])
    return float(mu)
