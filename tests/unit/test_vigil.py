import unittest

from nightglass.vigil import VigilRuntimeAuthority


class VigilAdapterTests(unittest.TestCase):
    def test_adapter_allows_only_synthetic_task_scoped_actions(self) -> None:
        adapter = VigilRuntimeAuthority()
        allowed = adapter.evaluate(
            action="draft_summary",
            resource="synthetic/task/1",
            authorized_actions=("draft_summary",),
            tenant_id="tenant-synthetic-001",
        )
        denied = adapter.evaluate(
            action="send_external",
            resource="synthetic/task/1",
            authorized_actions=("draft_summary",),
            tenant_id="tenant-synthetic-001",
        )
        self.assertTrue(allowed.allowed)
        self.assertFalse(denied.allowed)


if __name__ == "__main__":
    unittest.main()
