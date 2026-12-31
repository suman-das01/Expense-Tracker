import unittest
from pathlib import Path
from report import read


class ReportTests(unittest.TestCase):
    def test_month(self):
        path = Path("examples/demo.json")
        before = path.read_bytes()
        self.assertEqual(read(path, "2027-01"), {"Food": 80})
        self.assertEqual(read(path, "2026-01"), {})
        self.assertEqual(sum(read(path).values()), 100)
        self.assertEqual(path.read_bytes(), before)
