import unittest

from nightglass.models import stable_digest


class ModelTests(unittest.TestCase):
    def test_stable_digest_uses_canonical_mapping_order(self) -> None:
        self.assertEqual(stable_digest({"a": 1, "b": 2}), stable_digest({"b": 2, "a": 1}))


if __name__ == "__main__":
    unittest.main()

