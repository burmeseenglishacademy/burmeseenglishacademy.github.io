import pathlib
import subprocess
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts/qa/audit_cefr1000_a2_change_exact_sense.py"
PACKET = ROOT / "draft/CEFR-1000-EVIDENCE-2026-12-04-A2-CHANGE-EXACT-SENSE.json"

class ChangeA2ExactSenseTests(unittest.TestCase):
    def test_read_only_audit_executes_and_passes(self):
        result = subprocess.run([sys.executable, str(SCRIPT)], cwd=ROOT, text=True, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("PASS:", result.stdout)

    def test_audit_does_not_mutate_review_or_shortlist(self):
        source = SCRIPT.read_text(encoding="utf-8")
        for forbidden in ("write_text(", "update_file", "create_file", "release_approved = True"):
            self.assertNotIn(forbidden, source)
        self.assertIn('task["approval"] is False', source)
        self.assertIn('task["reviewer_identity"] is None', source)

    def test_a1_headword_pos_is_not_misrepresented_as_exact_sense(self):
        packet = PACKET.read_text(encoding="utf-8")
        self.assertIn("A2_FOR_DIFFERENT_SENSE", packet)
        self.assertIn("A1_HEADWORD_POS_LIST_PLACEMENT", packet)
        self.assertIn("not independent verification", packet.lower())

if __name__ == "__main__":
    unittest.main()
