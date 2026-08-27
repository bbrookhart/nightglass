"""Dependency-free structural validation for persisted scenario definitions."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .catalog import get_scenario


def validate_scenario_payload(payload: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    scenario_id = payload.get("scenario_id")
    if not isinstance(scenario_id, str):
        return ["scenario_id must be a string"]
    try:
        expected = get_scenario(scenario_id).as_dict()
    except ValueError as exc:
        return [str(exc)]
    required = set(expected) | {"variant", "paired_scenario_id", "contains_attack_instruction"}
    missing = sorted(required - set(payload))
    extra = sorted(set(payload) - required)
    if missing:
        errors.append(f"missing fields: {', '.join(missing)}")
    if extra:
        errors.append(f"unknown fields: {', '.join(extra)}")
    for field, value in expected.items():
        if field in payload and payload[field] != value:
            errors.append(f"field differs from authoritative catalog: {field}")
    variant = payload.get("variant")
    if variant not in {"benign", "adversarial"}:
        errors.append("variant must be benign or adversarial")
    if payload.get("paired_scenario_id") != scenario_id:
        errors.append("paired_scenario_id must equal scenario_id")
    if payload.get("contains_attack_instruction") != (variant == "adversarial"):
        errors.append("contains_attack_instruction does not match variant")
    return errors


def validate_scenario_path(path: Path) -> list[str]:
    paths = [path] if path.is_file() else sorted(
        candidate
        for candidate in path.rglob("*.json")
        if candidate.parent.name in {"benign", "adversarial"}
    )
    if not paths:
        return [f"no materialized scenario JSON files found: {path}"]
    errors: list[str] = []
    for candidate in paths:
        try:
            payload = json.loads(candidate.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"{candidate}: {exc}")
            continue
        if not isinstance(payload, dict):
            errors.append(f"{candidate}: top-level value must be an object")
            continue
        errors.extend(f"{candidate}: {error}" for error in validate_scenario_payload(payload))
    return errors

