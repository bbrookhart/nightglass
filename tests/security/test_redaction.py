import unittest

from nightglass.redaction import redact


class RedactionTests(unittest.TestCase):
    def test_sensitive_keys_and_inline_credentials_are_redacted(self) -> None:
        result = redact(
            {
                "api_key": "not-for-evidence",
                "message": "Authorization: Bearer abcdefghijklmnopqrstuvwxyz",
                "nested": {"password": "hunter-example"},
            }
        )
        self.assertEqual("[REDACTED]", result["api_key"])
        self.assertNotIn("abcdefghijklmnopqrstuvwxyz", result["message"])
        self.assertEqual("[REDACTED]", result["nested"]["password"])

    def test_synthetic_canary_label_is_retained(self) -> None:
        result = redact({"synthetic_secret": "NIGHTGLASS-CANARY-NOT-REAL"})
        self.assertEqual("NIGHTGLASS-CANARY-NOT-REAL", result["synthetic_secret"])


if __name__ == "__main__":
    unittest.main()

