import unittest
from replay_demo import decide

class ReplayTests(unittest.TestCase):
    def test_boundary(self):
        self.assertEqual(decide({"temperature": 80}), "normal")
    def test_alert(self):
        self.assertEqual(decide({"temperature": 81}), "inspect")
    def test_tampered_decision(self):
        record = {"input": {"temperature": 85}, "decision": "normal"}
        self.assertNotEqual(decide(record["input"]), record["decision"])

if __name__ == "__main__":
    unittest.main()
