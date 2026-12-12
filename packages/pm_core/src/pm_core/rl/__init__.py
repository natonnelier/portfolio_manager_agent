"""Deep RL agent (Jiang et al. 2017): environment, EIIE models, PVM, OSBL training.

Planned modules (docs/features/rl-agent.md):
- env.py: portfolio environment with price relatives y_t, mu_t cost and log-return reward.
- pvm.py: Portfolio-Vector Memory and transaction remainder factor.
- models/: EIIE topologies (CNN, LSTM, bidirectional RNN) with cash bias.
- osbl.py: online stochastic batch learning with geometric batch sampling.
- trainer.py: training loop, checkpoints, experiment tracking.
- benchmarks.py: Buy & Hold, UCRP, Best Stock.
"""
