from pm_core.config import load_risk_limits, load_universe


def test_universe_loads_with_cash_first() -> None:
    universe = load_universe()
    assert universe.symbols[0] == universe.base_asset.symbol == "USDC"
    assert len(universe.symbols) == len(universe.assets) + 1


def test_risk_limits_are_consistent() -> None:
    limits = load_risk_limits()
    assert limits.min_trade_notional_usd < limits.max_trade_notional_usd
    assert limits.max_weight_per_asset + limits.min_cash_weight <= 1
