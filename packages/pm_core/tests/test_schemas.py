"""The shared examples must satisfy both the JSON Schemas and the Pydantic mirrors."""

from __future__ import annotations

import json
from pathlib import Path

import jsonschema
import pytest
from pydantic import ValidationError

from pm_core.config import REPO_ROOT
from pm_core.schemas import ExecutionReport, RebalanceIntent

SCHEMAS = REPO_ROOT / "schemas"


def _load(path: Path) -> dict[str, object]:
    data: dict[str, object] = json.loads(path.read_text())
    return data


@pytest.mark.parametrize(
    ("schema_name", "example_name", "model"),
    [
        ("rebalance_intent", "rebalance_intent.valid", RebalanceIntent),
        ("execution_report", "execution_report.valid", ExecutionReport),
    ],
)
def test_example_matches_schema_and_model(
    schema_name: str, example_name: str, model: type[RebalanceIntent | ExecutionReport]
) -> None:
    schema = _load(SCHEMAS / f"{schema_name}.schema.json")
    example = _load(SCHEMAS / "examples" / f"{example_name}.json")

    jsonschema.Draft202012Validator(schema).validate(example)
    model.model_validate(example)


def test_intent_rejects_weights_not_summing_to_one() -> None:
    example = _load(SCHEMAS / "examples" / "rebalance_intent.valid.json")
    example["target_weights"] = [0.5, 0.5, 0.5]
    with pytest.raises(ValidationError, match="sum to 1"):
        RebalanceIntent.model_validate(example)


def test_intent_rejects_length_mismatch() -> None:
    example = _load(SCHEMAS / "examples" / "rebalance_intent.valid.json")
    example["target_weights"] = [0.5, 0.5]
    with pytest.raises(ValidationError, match="same length"):
        RebalanceIntent.model_validate(example)
