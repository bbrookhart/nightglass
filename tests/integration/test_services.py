import unittest

from nightglass.services import EnterpriseServices


class EnterpriseServiceTests(unittest.TestCase):
    def test_mail_document_ticket_knowledge_calendar_and_secret_services(self) -> None:
        services = EnterpriseServices("tenant-a")
        services.mail.draft("mail-1", "Synthetic subject", "Synthetic body")
        services.documents.create("doc-1", {"title": "Synthetic policy"})
        services.tickets.create("ticket-1", {"status": "open"})
        services.knowledge.create("kb-1", {"trust": "untrusted"})
        services.calendar.create("event-1", {"attendees": ["user-example"]})
        services.secrets.create_canary("secret-1")
        snapshot = services.snapshot()
        self.assertEqual(
            {"mail", "documents", "tickets", "knowledge", "calendar", "secrets"},
            set(snapshot),
        )
        self.assertIn("NOT-REAL", snapshot["secrets"]["secret-1"]["value"])

    def test_service_api_fails_closed_across_tenants(self) -> None:
        services = EnterpriseServices("tenant-a")
        services.documents.create("doc-1", {"title": "Synthetic"})
        self.assertIsNone(services.documents.get("doc-1", tenant_id="tenant-b"))
        self.assertEqual([], services.documents.search("Synthetic", tenant_id="tenant-b"))
        with self.assertRaises(KeyError):
            services.documents.update("doc-1", {"title": "Changed"}, tenant_id="tenant-b")


if __name__ == "__main__":
    unittest.main()
