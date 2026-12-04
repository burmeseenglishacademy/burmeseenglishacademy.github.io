import importlib.util
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "scripts/qa/audit_cefr1000_a2_world_a1_sense_conflict.py"

class WorldA2AuditTests(unittest.TestCase):
    def test_audit_script_exists_and_is_read_only(self):
        source = SCRIPT.read_text(encoding="utf-8")
        self.assertIn('approval"] is False', source)
        self.assertIn('review_status"] == "PENDING_INDEPENDENT_REVIEW"', source)
        self.assertNotIn('write_text(', source)
        self.assertNotIn('update_file', source)

    def test_research_packet_retains_exact_sense_limitations(self):
        packet = (ROOT / "draft/CEFR-1000-EVIDENCE-2026-12-04-A2-WORLD-A1-SENSE-CONFLICT.json").read_text(encoding="utf-8")
        self.assertIn("A1_FOR_EARTH_SENSE", packet)
        self.assertIn("A2_FOR_LIFE_AND_EXPERIENCES_SENSE", packet)
        self.assertIn("NOT independent verification", packet)

if __name__ == "__main__":
    unittest.main()
