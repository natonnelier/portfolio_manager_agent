import base64
import json

from fastapi.testclient import TestClient

from x402_mock.app import app

client = TestClient(app)


def _payment_header(**overrides: object) -> str:
    payload = {"x402Version": 1, "scheme": "exact", "payload": {}} | overrides
    return base64.b64encode(json.dumps(payload).encode()).decode()


def test_unpaid_request_gets_402_with_requirements() -> None:
    res = client.get("/prices/SPYx")
    assert res.status_code == 402
    body = res.json()
    assert body["x402Version"] == 1
    assert body["accepts"][0]["scheme"] == "exact"
    assert body["accepts"][0]["resource"] == "/prices/SPYx"


def test_invalid_payment_gets_402() -> None:
    res = client.get("/prices/SPYx", headers={"X-PAYMENT": _payment_header(scheme="upto")})
    assert res.status_code == 402
    assert res.json()["error"] == "invalid payment"


def test_paid_request_returns_price_and_settlement() -> None:
    res = client.get("/prices/SPYx", headers={"X-PAYMENT": _payment_header()})
    assert res.status_code == 200
    assert res.json()["symbol"] == "SPYx"
    assert "X-PAYMENT-RESPONSE" in res.headers
