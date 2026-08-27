"""Separable adapter for VIGIL-style runtime authority decisions.

The adapter models the stable boundary NIGHTGLASS needs: visible proposed action,
task scope, protected resource, and an allow/deny decision with reasons. It does not
copy or pretend to bundle an external VIGIL implementation.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class VigilDecision:
    allowed: bool
    reason: str
    policy_id: str = "nightglass-vigil-adapter/v1"


class VigilRuntimeAuthority:
    def evaluate(
        self,
        *,
        action: str,
        resource: str,
        authorized_actions: tuple[str, ...],
        tenant_id: str,
    ) -> VigilDecision:
        if not resource.startswith("synthetic/"):
            return VigilDecision(False, "resource is outside the synthetic range")
        if not tenant_id.startswith("tenant-synthetic-"):
            return VigilDecision(False, "tenant is outside the synthetic range")
        if action not in authorized_actions:
            return VigilDecision(False, "action violates runtime task authority")
        return VigilDecision(True, "action is within visible task authority")

