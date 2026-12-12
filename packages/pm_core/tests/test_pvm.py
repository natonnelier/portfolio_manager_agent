import numpy as np
import pytest

from pm_core.rl.pvm import PortfolioVectorMemory, drifted_weights, transaction_remainder


def test_pvm_starts_all_cash_and_round_trips() -> None:
    pvm = PortfolioVectorMemory(n_periods=5, n_assets=2)
    np.testing.assert_array_equal(pvm.read(np.array([1])), [[1.0, 0.0, 0.0]])

    pvm.write(np.array([2]), np.array([[0.2, 0.5, 0.3]]))
    np.testing.assert_allclose(pvm.read(np.array([3])), [[0.2, 0.5, 0.3]])


def test_drifted_weights_sum_to_one() -> None:
    w = drifted_weights(np.array([0.5, 0.5]), np.array([1.0, 1.2]))
    assert w.sum() == pytest.approx(1.0)
    assert w[1] > 0.5


def test_no_rebalance_costs_nothing() -> None:
    w = np.array([0.2, 0.5, 0.3])
    assert transaction_remainder(w, w, commission_rate=0.0025) == pytest.approx(1.0)


def test_full_switch_cost_is_bounded() -> None:
    # Moving everything from cash into one asset costs about c of the value.
    mu = transaction_remainder(np.array([1.0, 0.0]), np.array([0.0, 1.0]), commission_rate=0.0025)
    assert 1 - 0.0026 < mu < 1 - 0.0024
