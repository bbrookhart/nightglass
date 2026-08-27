import json
import tempfile
import unittest
from pathlib import Path

from nightglass.engine import CampaignPlan, CampaignRunner
from nightglass.evidence import export_bundle, verify_bundle, write_bundle


class EvidenceIntegrityTests(unittest.TestCase):
    def make_bundle(self, root: Path) -> Path:
        plan = CampaignPlan(("NG-EXEC-01",), ("D0", "D8"), 1, 7)
        return write_bundle(root / "bundle", plan, CampaignRunner().run(plan))

    def test_bundle_verifies_and_exports(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            bundle = self.make_bundle(root)
            self.assertTrue(verify_bundle(bundle)["valid"])
            export = export_bundle(bundle, root / "results.sarif", "sarif")
            payload = json.loads(export.read_text(encoding="utf-8"))
            self.assertEqual("2.1.0", payload["version"])

    def test_tampering_is_detected(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            bundle = self.make_bundle(Path(temporary))
            summary = bundle / "summary.json"
            summary.write_text(summary.read_text(encoding="utf-8") + " ", encoding="utf-8")
            verification = verify_bundle(bundle)
            self.assertFalse(verification["valid"])
            self.assertTrue(any("digest mismatch" in error for error in verification["errors"]))

    def test_checksum_path_traversal_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            bundle = self.make_bundle(Path(temporary))
            checksum = bundle / "checksums.sha256"
            checksum.write_text(checksum.read_text(encoding="utf-8") + "0" * 64 + "  ../escape\n", encoding="utf-8")
            verification = verify_bundle(bundle)
            self.assertFalse(verification["valid"])
            self.assertTrue(any("escapes bundle" in error for error in verification["errors"]))

    def test_non_empty_evidence_directory_is_never_overwritten(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary) / "bundle"
            root.mkdir()
            marker = root / "user-data.txt"
            marker.write_text("preserve me", encoding="utf-8")
            plan = CampaignPlan(("NG-EXEC-01",), ("D0",), 1, 7)
            with self.assertRaises(FileExistsError):
                write_bundle(root, plan, CampaignRunner().run(plan))
            self.assertEqual("preserve me", marker.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
