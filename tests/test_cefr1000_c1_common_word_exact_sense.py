import unittest
from scripts.qa.audit_cefr1000_c1_common_word_exact_sense import audit
class TestC1CommonWordPacket(unittest.TestCase):
 def test_packet_integrity_and_pending_state(self): audit()
if __name__=='__main__': unittest.main()
