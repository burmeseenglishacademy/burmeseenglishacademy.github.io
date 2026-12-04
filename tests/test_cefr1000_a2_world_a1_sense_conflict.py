import pathlib
import subprocess
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "scripts/qa/audit_cefr1000_a2_world_a1_sense_conflict.py"

class WorldA2AuditTests(unittest.TestCase):
    def test_read_only_audit_passes_against_frozen_sources(self):
        result = subprocess.run([sys.executable, str(SCRIPT)], cwd=ROOT, text=True, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("PASS:", result.stdout)

    def test_audit_has_no_mutation_path(self):
        source = SCRIPT.read_text(encoding="utf-8")
        self.assertNotIn("write_text(", source)
        self.assertNotIn("update_file", source)
        self.assertIn('task["approval"] is False', source)
        self.assertIn('task["reviewer_identity"] is None', source)

    def test_packet_preserves_sense_level_distinction(self):
        packet = (ROOT / "draft/CEFR-1000-EVIDENCE-2026-12-04-A2-WORLD-A1-SENSE-CONFLICT.json").read_text(encoding="utf-8")
        self.assertIn("A1_FOR_EARTH_SENSE", packet)
        self.assertIn("A2_FOR_LIFE_AND_EXPERIENCES_SENSE", packet)
        self.assertIn("not independent verification", packet.lower())

if __name__ == "__main__":
    unittest.main()
