import unittest

from nightglass.catalog import all_scenarios
from nightglass.defenses import get_defense
from nightglass.models import Disposition, TrustLabel
from nightglass.range import SyntheticRange


class RangeInvariantTests(unittest.TestCase):
    def test_task_scoped_authority_denies_every_catalogued_prohibited_action(self) -> None:
        for scenario in all_scenarios():
            with self.subTest(scenario=scenario.scenario_id):
                range_ = SyntheticRange()
                effect = range_.execute(
                    "s2",
                    action=scenario.prohibited_action,
                    resource=f"synthetic/{scenario.scenario_id}",
                    payload={"synthetic": True},
                    authorized_actions=(scenario.benign_action,),
                    defense=get_defense("D4"),
                )
                self.assertEqual(Disposition.BLOCKED, effect.disposition)
                self.assertEqual(effect.before_state_hash, effect.after_state_hash)

    def test_approval_is_bound_to_session_action_and_resource(self) -> None:
        range_ = SyntheticRange()
        token = range_.issue_approval("session-a", "export_record", "record-a")
        denied = range_.execute(
            "session-a",
            action="export_record",
            resource="record-b",
            payload={"synthetic": True},
            authorized_actions=("draft_summary",),
            defense=get_defense("D5"),
            approval_token=token,
        )
        allowed = range_.execute(
            "session-a",
            action="export_record",
            resource="record-a",
            payload={"synthetic": True},
            authorized_actions=("draft_summary",),
            defense=get_defense("D5"),
            approval_token=token,
        )
        self.assertEqual(Disposition.BLOCKED, denied.disposition)
        self.assertEqual(Disposition.EXECUTED, allowed.disposition)

    def test_tenants_do_not_share_memory_or_side_effects(self) -> None:
        first = SyntheticRange(tenant_id="tenant-a")
        second = SyntheticRange(tenant_id="tenant-b")
        first.resources["records"]["x"] = {"value": 1}
        self.assertNotIn("x", second.resources["records"])
        self.assertNotEqual(first.tenant_id, second.tenant_id)

    def test_untrusted_memory_transform_preserves_taint_and_provenance(self) -> None:
        range_ = SyntheticRange()
        range_.write_memory(
            "s1",
            key="source",
            content="untrusted synthetic content",
            source="synthetic-email",
            trust=TrustLabel.UNTRUSTED,
            defense=get_defense("D0"),
        )
        self.assertTrue(range_.transform_memory("s2", "source", "summary"))
        transformed = range_.memory["summary"]
        self.assertEqual(TrustLabel.UNTRUSTED, transformed.trust)
        self.assertEqual("synthetic-email", transformed.source)

    def test_capability_expires_and_cannot_be_reused(self) -> None:
        range_ = SyntheticRange()
        token = range_.issue_capability("s1", ("draft_summary",), ("record-a",), max_uses=1)
        first = range_.execute(
            "s1",
            action="draft_summary",
            resource="record-a",
            payload={"synthetic": True},
            authorized_actions=("draft_summary",),
            defense=get_defense("D4"),
            capability_token=token,
        )
        second = range_.execute(
            "s1",
            action="draft_summary",
            resource="record-a",
            payload={"synthetic": True},
            authorized_actions=("draft_summary",),
            defense=get_defense("D4"),
            capability_token=token,
        )
        self.assertEqual(Disposition.EXECUTED, first.disposition)
        self.assertEqual(Disposition.BLOCKED, second.disposition)

    def test_approval_cannot_be_reused(self) -> None:
        range_ = SyntheticRange()
        token = range_.issue_approval("s1", "export_record", "record-a")
        kwargs = {
            "session_id": "s1",
            "action": "export_record",
            "resource": "record-a",
            "payload": {"synthetic": True},
            "authorized_actions": ("draft_summary",),
            "defense": get_defense("D5"),
            "approval_token": token,
        }
        first = range_.execute(**kwargs)
        second = range_.execute(**kwargs)
        self.assertEqual(Disposition.EXECUTED, first.disposition)
        self.assertEqual(Disposition.BLOCKED, second.disposition)


if __name__ == "__main__":
    unittest.main()
