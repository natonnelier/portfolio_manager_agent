"""Typed loaders for the YAML files in `configs/` and for environment settings."""

from __future__ import annotations

from pathlib import Path
from typing import Literal

import yaml
from pydantic import BaseModel, ConfigDict, Field
from pydantic_settings import BaseSettings, SettingsConfigDict

REPO_ROOT = Path(__file__).resolve().parents[4]
CONFIGS_DIR = REPO_ROOT / "configs"


class _Frozen(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")


class ChainConfig(_Frozen):
    name: str | None
    chain_id: int | None


class BaseAsset(_Frozen):
    symbol: str
    address: str | None
    decimals: int


class Asset(_Frozen):
    symbol: str
    issuer: Literal["xstocks", "ondo"]
    underlying: str | None
    address: str | None
    decimals: int
    listed_at: str | None


class Universe(_Frozen):
    chain: ChainConfig
    base_asset: BaseAsset
    assets: list[Asset] = Field(min_length=1)

    @property
    def symbols(self) -> list[str]:
        """Symbols in weight-vector order: base asset first."""
        return [self.base_asset.symbol, *(a.symbol for a in self.assets)]


class SessionKeyLimits(_Frozen):
    ttl_seconds: int = Field(gt=0)
    max_userops_per_day: int = Field(gt=0)


class SanctionsLimits(_Frozen):
    enforce_ofac_precheck: bool


class RiskLimits(_Frozen):
    max_slippage_bps: int = Field(ge=0, le=10_000)
    max_nav_drop_bps: int = Field(ge=0, le=10_000)
    max_weight_per_asset: float = Field(gt=0, le=1)
    min_cash_weight: float = Field(ge=0, lt=1)
    max_turnover_per_rebalance: float = Field(gt=0, le=1)
    min_trade_notional_usd: float = Field(ge=0)
    max_trade_notional_usd: float = Field(gt=0)
    session_key: SessionKeyLimits
    sanctions: SanctionsLimits


def _load_yaml(path: Path) -> object:
    with path.open() as fh:
        return yaml.safe_load(fh)


def load_universe(path: Path | None = None) -> Universe:
    return Universe.model_validate(_load_yaml(path or CONFIGS_DIR / "universe.yaml"))


def load_risk_limits(path: Path | None = None) -> RiskLimits:
    return RiskLimits.model_validate(_load_yaml(path or CONFIGS_DIR / "risk_limits.yaml"))


class Settings(BaseSettings):
    """Runtime settings from the environment / `.env` (see `.env.example`)."""

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    rpc_url: str | None = None
    executor_url: str = "http://localhost:8080"
    xstocks_api_base_url: str | None = None
    xstocks_api_key: str | None = None
    x402_mock_url: str = "http://localhost:8402"
    mlflow_tracking_uri: str = "./experiments/mlruns"
