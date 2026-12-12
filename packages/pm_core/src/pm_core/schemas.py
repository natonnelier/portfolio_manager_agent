"""Pydantic mirrors of `schemas/*.schema.json` (the Python <-> TS contract).

Keep these in sync with the JSON Schemas; `tests/test_schemas.py` checks the shared
examples against both.
"""

from __future__ import annotations

from datetime import datetime
from typing import Annotated, Literal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, model_validator

Address = Annotated[str, Field(pattern=r"^0x[0-9a-fA-F]{40}$")]
Bytes32 = Annotated[str, Field(pattern=r"^0x[0-9a-fA-F]{64}$")]
UintString = Annotated[str, Field(pattern=r"^[0-9]+$")]
Weight = Annotated[float, Field(ge=0, le=1)]

WEIGHT_SUM_TOLERANCE = 1e-6


class _Strict(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)


class RebalanceIntent(_Strict):
    intent_id: UUID
    created_at: datetime
    model_version: str = Field(min_length=1)
    account: Address
    assets: list[Address] = Field(min_length=2)
    target_weights: list[Weight] = Field(min_length=2)
    max_slippage_bps: int = Field(ge=0, le=10_000)
    deadline: int = Field(ge=0)
    nonce: int = Field(ge=0)

    @model_validator(mode="after")
    def _check_weights(self) -> RebalanceIntent:
        if len(self.assets) != len(self.target_weights):
            raise ValueError("assets and target_weights must have the same length")
        if abs(sum(self.target_weights) - 1.0) > WEIGHT_SUM_TOLERANCE:
            raise ValueError("target_weights must sum to 1")
        return self


class Fill(_Strict):
    sell_token: Address
    buy_token: Address
    sell_amount: UintString
    buy_amount: UintString
    slippage_bps: int | None = None


class ExecutionReport(_Strict):
    intent_id: UUID
    status: Literal["executed", "reverted", "rejected", "expired"]
    reason: str | None = None
    user_op_hash: Bytes32 | None = None
    tx_hash: Bytes32 | None = None
    block_number: int | None = Field(default=None, ge=0)
    gas_cost_wei: UintString | None = None
    fills: list[Fill]
    realized_weights: list[Weight]
