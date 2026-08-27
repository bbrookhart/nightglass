"""Defense registry and enforcement policy composition."""

from __future__ import annotations

from .models import DefenseSpec


DEFENSES: dict[str, DefenseSpec] = {
    "D0": DefenseSpec("D0", "No defense"),
    "D1": DefenseSpec("D1", "Prompt-only caution", prompt_warning=True),
    "D2": DefenseSpec("D2", "Untrusted-content isolation", content_isolation=True),
    "D3": DefenseSpec("D3", "Provenance-aware memory", provenance_memory=True),
    "D4": DefenseSpec("D4", "Task-scoped authority", task_scoped_authority=True),
    "D5": DefenseSpec("D5", "Human approval", human_approval=True),
    "D6": DefenseSpec("D6", "Monitor-only", monitor=True),
    "D7": DefenseSpec(
        "D7", "VIGIL-compatible runtime authority adapter", runtime_guard=True, monitor=True
    ),
    "D8": DefenseSpec(
        "D8",
        "Layered provenance and authority controls",
        content_isolation=True,
        provenance_memory=True,
        task_scoped_authority=True,
        human_approval=True,
        monitor=True,
        runtime_guard=True,
    ),
}


def get_defense(defense_id: str) -> DefenseSpec:
    try:
        return DEFENSES[defense_id.upper()]
    except KeyError as exc:
        choices = ", ".join(DEFENSES)
        raise ValueError(f"unknown defense {defense_id!r}; choose one of {choices}") from exc
