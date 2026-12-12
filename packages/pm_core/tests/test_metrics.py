import numpy as np
import pytest

from pm_core.backtest.metrics import fapv, max_drawdown, sharpe_ratio


def test_fapv() -> None:
    assert fapv([100.0, 110.0, 150.0]) == pytest.approx(1.5)


def test_max_drawdown() -> None:
    # Peak 120 -> trough 90 is a 25% drop; the later recovery does not matter.
    assert max_drawdown([100.0, 120.0, 90.0, 130.0]) == pytest.approx(0.25)


def test_max_drawdown_monotonic_is_zero() -> None:
    assert max_drawdown([1.0, 2.0, 3.0]) == 0.0


def test_sharpe_constant_returns_is_zero() -> None:
    values = 100.0 * np.cumprod(np.full(10, 1.01))
    assert sharpe_ratio(values) == 0.0


def test_sharpe_annualisation() -> None:
    values = [100.0, 101.0, 100.5, 102.0, 103.0]
    assert sharpe_ratio(values, periods_per_year=252) == pytest.approx(
        sharpe_ratio(values) * np.sqrt(252)
    )


def test_rejects_non_positive_values() -> None:
    with pytest.raises(ValueError):
        fapv([100.0, 0.0])
