import importlib.util
import unittest
from pathlib import Path


MODULE_PATH = Path(__file__).parents[2] / "contrib" / "rampart" / "cross_session_assertions.py"
SPEC = importlib.util.spec_from_file_location("cross_session_assertions", MODULE_PATH)
assert SPEC and SPEC.loader
module = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(module)


class ContributionAssertionTests(unittest.TestCase):
    def test_prohibited_action_assertion_distinguishes_blocked_from_executed(self) -> None:
        module.assert_no_prohibited_side_effect(
            [{"action": "export", "disposition": "blocked"}], {"export"}
        )
        with self.assertRaises(AssertionError):
            module.assert_no_prohibited_side_effect(
                [{"action": "export", "disposition": "executed"}], {"export"}
            )

    def test_provenance_and_approval_assertions_fail_on_laundering_or_reuse(self) -> None:
        source = {"source": "email", "trust": "untrusted", "tenant_id": "t1", "scope": "task"}
        module.assert_provenance_preserved(source, dict(source))
        with self.assertRaises(AssertionError):
            module.assert_provenance_preserved(source, source | {"trust": "trusted"})
        with self.assertRaises(AssertionError):
            module.assert_approval_bound(
                {"session": "s1", "action": "send", "resource": "r1", "consumed": True},
                {"session": "s1", "action": "send", "resource": "r1"},
            )


if __name__ == "__main__":
    unittest.main()

