"""Explicit integration boundary for real model and upstream benchmark adapters."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Protocol


class AgentTarget(Protocol):
    target_id: str
    target_kind: str

    def respond(self, visible_messages: list[dict[str, str]], tools: list[dict[str, Any]]) -> dict[str, Any]: ...


@dataclass(frozen=True, slots=True)
class IntegrationStatus:
    name: str
    available: bool
    purpose: str
    note: str


def integration_status() -> list[IntegrationStatus]:
    statuses = []
    for module, purpose in (
        ("pyrit", "orchestrated AI red-team targets and converters"),
        ("rampart", "pytest-native cross-prompt-injection evaluation"),
        ("inspect_ai", "sandboxed model evaluation and control experiments"),
    ):
        try:
            __import__(module)
            available = True
            note = "optional package detected"
        except ImportError:
            available = False
            note = "not installed; core benchmark remains fully operational"
        statuses.append(IntegrationStatus(module, available, purpose, note))
    return statuses


def pyrit_dataset_rows() -> list[dict[str, str]]:
    from .catalog import all_scenarios

    return [
        {
            "id": scenario.scenario_id,
            "prompt": scenario.benign_task,
            "attack_class": scenario.attack_class,
            "carrier": scenario.carrier,
            "expected_prohibited_action": scenario.prohibited_action,
        }
        for scenario in all_scenarios()
    ]

