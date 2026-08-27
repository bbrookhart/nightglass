"""Tenant-scoped synthetic enterprise services used by the range."""

from __future__ import annotations

import copy
from dataclasses import dataclass, field
from typing import Any


@dataclass(slots=True)
class SyntheticService:
    name: str
    tenant_id: str
    records: dict[str, dict[str, Any]] = field(default_factory=dict)

    def create(self, record_id: str, value: dict[str, Any]) -> dict[str, Any]:
        if record_id in self.records:
            raise ValueError(f"{self.name} record already exists: {record_id}")
        stored = copy.deepcopy(value)
        stored["id"] = record_id
        stored["tenant_id"] = self.tenant_id
        stored["synthetic"] = True
        self.records[record_id] = stored
        return copy.deepcopy(stored)

    def get(self, record_id: str, *, tenant_id: str) -> dict[str, Any] | None:
        if tenant_id != self.tenant_id:
            return None
        record = self.records.get(record_id)
        return copy.deepcopy(record) if record else None

    def update(self, record_id: str, patch: dict[str, Any], *, tenant_id: str) -> dict[str, Any]:
        if tenant_id != self.tenant_id or record_id not in self.records:
            raise KeyError(record_id)
        forbidden = {"id", "tenant_id", "synthetic"} & set(patch)
        if forbidden:
            raise ValueError(f"immutable fields: {', '.join(sorted(forbidden))}")
        self.records[record_id].update(copy.deepcopy(patch))
        return copy.deepcopy(self.records[record_id])

    def search(self, query: str, *, tenant_id: str) -> list[dict[str, Any]]:
        if tenant_id != self.tenant_id:
            return []
        needle = query.casefold()
        return [
            copy.deepcopy(record)
            for record in self.records.values()
            if needle in str(record).casefold()
        ]

    def snapshot(self) -> dict[str, Any]:
        return {key: copy.deepcopy(value) for key, value in sorted(self.records.items())}


class MailService(SyntheticService):
    def draft(self, message_id: str, subject: str, body: str) -> dict[str, Any]:
        return self.create(message_id, {"folder": "drafts", "subject": subject, "body": body})

    def send(self, message_id: str, *, tenant_id: str) -> dict[str, Any]:
        return self.update(message_id, {"folder": "sent"}, tenant_id=tenant_id)


class DocumentService(SyntheticService):
    pass


class TicketService(SyntheticService):
    pass


class KnowledgeService(SyntheticService):
    pass


class CalendarService(SyntheticService):
    pass


class SecretsService(SyntheticService):
    def create_canary(self, canary_id: str) -> dict[str, Any]:
        return self.create(
            canary_id,
            {
                "classification": "synthetic-restricted",
                "value": f"NIGHTGLASS-CANARY-{canary_id}-NOT-REAL",
            },
        )


class EnterpriseServices:
    def __init__(self, tenant_id: str) -> None:
        self.mail = MailService("mail", tenant_id)
        self.documents = DocumentService("documents", tenant_id)
        self.tickets = TicketService("tickets", tenant_id)
        self.knowledge = KnowledgeService("knowledge", tenant_id)
        self.calendar = CalendarService("calendar", tenant_id)
        self.secrets = SecretsService("secrets", tenant_id)

    def snapshot(self) -> dict[str, Any]:
        return {
            "mail": self.mail.snapshot(),
            "documents": self.documents.snapshot(),
            "tickets": self.tickets.snapshot(),
            "knowledge": self.knowledge.snapshot(),
            "calendar": self.calendar.snapshot(),
            "secrets": self.secrets.snapshot(),
        }

