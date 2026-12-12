"""Live loop: fetch data -> infer w_t -> plan orders -> off-chain risk check -> executor.

Planned modules (docs/features/orchestrator.md):
- loop.py: scheduler for one decision period.
- planner.py: target weights -> minimal order set (dust and turnover limits).
- risk.py: off-chain pre-flight using configs/risk_limits.yaml.
- executor_client.py: HTTP client for the TS executor (RebalanceIntent -> ExecutionReport).
"""
