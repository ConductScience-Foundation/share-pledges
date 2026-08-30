from __future__ import annotations

import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
PLEDGE_PATH = ROOT / "pledges" / "collections" / "ccdi-data-catalog.json"
SIGNALS = {
    "S1", "S2", "S3", "S4", "S5",
    "H1", "H2", "H3", "H4", "H5",
    "A1", "A2", "A3", "A4", "A5",
    "R1", "R2", "R3", "R4", "R5",
    "E1", "E2", "E3", "E4", "E5",
}


class CcdiCollectionPledgeTests(unittest.TestCase):
    def test_ccdi_collection_pledge_has_a_complete_fixed_partition(self) -> None:
        pledge = json.loads(PLEDGE_PATH.read_text(encoding="utf-8"))
        supported = set(pledge["supported_signals"])
        unsupported = set(pledge["unsupported_signal_ids"])

        self.assertEqual("1.0.0", pledge["collection_pledge_version"])
        self.assertEqual("community_assessed", pledge["status"])
        self.assertEqual({"S4", "H1", "H5", "E1", "E3"}, supported)
        self.assertFalse(supported & unsupported)
        self.assertEqual(SIGNALS, supported | unsupported)
        self.assertEqual(5, pledge["ceiling"]["supported_signal_count"])
        self.assertEqual(20, pledge["ceiling"]["max_possible_score"])
        self.assertEqual(450, pledge["source_snapshot"]["expected_record_count"])
        self.assertRegex(pledge["adapter"]["implementation_commit"], r"^[0-9a-f]{40}$")
        self.assertRegex(pledge["adapter"]["profile_sha256"], r"^[0-9a-f]{64}$")
        self.assertIn(
            pledge["adapter"]["implementation_commit"],
            pledge["adapter"]["implementation_url"],
        )
        for signal_id, mapping in pledge["supported_signals"].items():
            self.assertTrue(mapping["fields"], signal_id)
            self.assertTrue(mapping["form_ids"], signal_id)
            self.assertEqual("complete", mapping["source_completeness"], signal_id)


if __name__ == "__main__":
    unittest.main()
