"""Run with python3 -B -m unittest discover -s tests -v from the repository root."""

from pathlib import Path
import subprocess
import sys
import unittest


class CheckSetup(unittest.TestCase):
    def check(self, arguments, *expected, invalid=False):
        script = Path(__file__).resolve().parents[1] / "scripts" / "check_setup.py"
        result = subprocess.run([sys.executable, "-B", str(script), *arguments.split()],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 2 if invalid else 0, result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        for item in expected:
            if invalid:
                self.assertIn(item, result.stderr)
            else:
                self.assertIn(item, result.stdout.splitlines())

    def test_rollover(self):
        self.check("deadline 2026-12-31T23:59 America/New_York",
                   "utc=2027-01-01T04:59:00+00:00",
                   "local=2027-01-01T12:59:00+08:00 [Asia/Shanghai]")
        self.check("deadline 2026-01-01T01:00 Asia/Shanghai --local UTC",
                   "local=2025-12-31T17:00:00+00:00 [UTC]")

    def test_zone_transitions(self):
        self.check("deadline 2026-03-29T02:30+01:00 Europe/Paris", "nonexistent", invalid=True)
        self.check("deadline 2026-10-25T02:30 Europe/Paris", "ambiguous", invalid=True)
        self.check("deadline 2026-10-25T02:30+02:00 Europe/Paris", "utc=2026-10-25T00:30:00+00:00")
        self.check("deadline 2026-10-25T02:30+01:00 Europe/Paris", "utc=2026-10-25T01:30:00+00:00")
        self.check("deadline 2026-10-25T02:30+03:00 Europe/Paris", "does not match", invalid=True)

    def test_windows(self):
        self.check("band freq 200 0 1 --window 150 210 --window 90 140",
                   "observed=[100, 200]", "coverage=partial", "covered=[100, 140], [150, 200]")
        self.check("band freq 200 0 1 --window 150 200 --window 115 125 --window 100 150",
                   "coverage=full", "covered=[100, 200]")
        self.check("band wave 2.6 -0.2 0.1 --window 2 2.86", "observed=[2.08, 2.86]", "coverage=full")
        self.check("band wave 1 0 1 --window 2 3", "coverage=partial", "covered=[2, 2]")
        self.check("band freq 10 1 1 --window 5 6", "coverage=full")
        self.check("band freq 1 2 2 --window 0.1 0.333333333333333333", "coverage=none")

    def test_repeated_blocks(self):
        self.check("time --block 3 0.1 0.2 --shared 0.1 --cap 1",
                   "net_h=0.3", "block_overhead_h=0.6", "total_h=1", "cap_status=equal")
        self.check("time --block 2 2 0.5 --block 3 1 0.15 --shared 0.25 --cap 9",
                   "total_h=8.7", "remaining_h=0.3", "cap_status=below")
        self.check("time --block 1 1 1e-30 --cap 1",
                   "remaining_h=-0." + "0" * 29 + "1", "cap_status=exceeded")

    def test_invalid(self):
        for args in ("deadline 2026-12-29T23:59 Missing/Zone",
                     "deadline 2026-02-29T23:59 UTC", "deadline 2026-06-01T12:00+00:60 UTC",
                     "band freq 1 -1 0 --window 1 2", "band wave 1 2 1 --window 1 2",
                     "band wave nan 1 2 --window 1 2", "band freq 1 1 2 --window 2 1",
                     "time --block 1.1 1 2", "time --block 1 0 1", "time --block 1 1 -0.1",
                     "time --block 1 1 2 --shared -1", "time --block 1 inf 2",
                     "time --block 1 1e9999999999 2", "time --block 1 1 2 --cap 0"):
            with self.subTest(args=args):
                self.check(args, invalid=True)


if __name__ == "__main__":
    unittest.main()
