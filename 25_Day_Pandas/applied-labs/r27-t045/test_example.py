import io
import subprocess
import sys
import unittest
from decimal import Decimal
from pathlib import Path

from example import aggregate, format_report

FIXTURE = "A,2\nA,3\nB,4\n"
BAD = "A,2\nA,x\n\nB,4\nB,\nC,1,9\n"


class AggregateTests(unittest.TestCase):
    def test_spec_example(self):
        groups, errors = aggregate(io.StringIO(FIXTURE))
        self.assertEqual(groups["A"], {"count": 2, "sum": Decimal("5")})
        self.assertEqual(groups["B"], {"count": 1, "sum": Decimal("4")})
        self.assertEqual(errors, [])

    def test_malformed_rows_report_line_numbers(self):
        groups, errors = aggregate(io.StringIO(BAD))
        self.assertEqual([e[0] for e in errors], [2, 5, 6])
        self.assertEqual(groups["A"]["count"], 1)  # bad row not counted
        self.assertEqual(groups["B"]["sum"], Decimal("4"))

    def test_nothing_silently_dropped(self):
        groups, errors = aggregate(io.StringIO(BAD))
        counted = sum(g["count"] for g in groups.values())
        non_blank = len([l for l in BAD.splitlines() if l.strip()])
        self.assertEqual(counted + len(errors), non_blank)

    def test_two_isolated_runs_agree(self):
        script = Path(__file__).with_name("example.py")
        outs = [subprocess.run([sys.executable, str(script)],
                               capture_output=True, text=True, check=True).stdout
                for _ in range(2)]
        self.assertEqual(outs[0], outs[1])
        self.assertIn("A(count=2,sum=5)", outs[0])


if __name__ == "__main__":
    unittest.main()