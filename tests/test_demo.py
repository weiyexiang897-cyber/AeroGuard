import json
import unittest
from pathlib import Path


class DemoTest(unittest.TestCase):
    def test_demo(self):
        path = Path(__file__).resolve().parents[1] / "shared/sample_data/demo.jsonl"
        rows = [json.loads(line) for line in path.read_text().splitlines()]
        self.assertGreaterEqual(len(rows), 2)
        previous = -1
        for row in rows:
            self.assertEqual(row["source"], "synthetic")
            self.assertEqual(row["flight_id"], "demo")
            self.assertGreater(row["timestamp_us"], previous)
            previous = row["timestamp_us"]
            self.assertIn("altitude_m", row)
            self.assertIn("rssi_dbm", row)
