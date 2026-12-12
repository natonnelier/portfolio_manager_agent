"""Price endpoint gated by HTTP 402 Payment Required, following the x402 flow.

1. Client calls GET /prices/{symbol} without payment -> 402 with payment requirements.
2. Client retries with an `X-PAYMENT` header (base64-encoded JSON payment payload).
3. Server verifies the payment and returns the data plus `X-PAYMENT-RESPONSE`.

Payment verification is a stub for now: any well-formed payload for the "exact"
scheme is accepted. TODO(phase-4): verify the signed transfer authorization
on the local fork (or through a facilitator) before serving data.
"""

from __future__ import annotations

import base64
import binascii
import json
import os
from typing import Any

from fastapi import FastAPI, Header, Response
from fastapi.responses import JSONResponse

X402_VERSION = 1
PRICE_PER_CALL_BASE_UNITS = "1000"  # 0.001 USDC (6 decimals)

app = FastAPI(title="x402 mock price API")

# Deterministic fake quotes so demos and tests are reproducible.
_FAKE_PRICES: dict[str, float] = {"SPYx": 600.0, "QQQx": 520.0, "AAPLx": 230.0, "USDY": 1.1}


def _requirements(resource: str) -> dict[str, Any]:
    return {
        "scheme": "exact",
        "network": os.environ.get("X402_NETWORK", "local-fork"),
        "maxAmountRequired": PRICE_PER_CALL_BASE_UNITS,
        "resource": resource,
        "description": "Spot price for one tokenized asset",
        "mimeType": "application/json",
        "payTo": os.environ.get("X402_PAY_TO", "0x" + "0" * 40),
        "maxTimeoutSeconds": 60,
        "asset": os.environ.get("X402_ASSET", "0x" + "0" * 40),
    }


def _decode_payment(header: str) -> dict[str, Any] | None:
    try:
        payload = json.loads(base64.b64decode(header, validate=True))
    except (binascii.Error, ValueError):
        return None
    return payload if isinstance(payload, dict) else None


def _payment_is_valid(payload: dict[str, Any]) -> bool:
    return payload.get("x402Version") == X402_VERSION and payload.get("scheme") == "exact"


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/prices/{symbol}", response_model=None)
def price(
    symbol: str, response: Response, x_payment: str | None = Header(default=None)
) -> JSONResponse | dict[str, Any]:
    resource = f"/prices/{symbol}"
    payload = _decode_payment(x_payment) if x_payment else None
    if payload is None or not _payment_is_valid(payload):
        return JSONResponse(
            status_code=402,
            content={
                "x402Version": X402_VERSION,
                "error": "X-PAYMENT header is required" if x_payment is None else "invalid payment",
                "accepts": [_requirements(resource)],
            },
        )
    if symbol not in _FAKE_PRICES:
        return JSONResponse(status_code=404, content={"error": f"unknown symbol {symbol}"})

    settlement = {
        "success": True,
        "transaction": None,
        "network": _requirements(resource)["network"],
    }
    response.headers["X-PAYMENT-RESPONSE"] = base64.b64encode(
        json.dumps(settlement).encode()
    ).decode()
    return {"symbol": symbol, "price": _FAKE_PRICES[symbol], "currency": "USD"}


def main() -> None:
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", "8402")))
