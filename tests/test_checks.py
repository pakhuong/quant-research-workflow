"""Exercise the installed commands from unrelated working directories."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"


class CommandTests(unittest.TestCase):
    def run_check(self, script, *args, failure=None, csv=None):
        with tempfile.TemporaryDirectory() as directory:
            if csv is not None:
                Path(directory, "input.csv").write_text(csv, encoding="utf-8")
            result = subprocess.run(
                [sys.executable, "-B", str(SCRIPTS / script), *args],
                cwd=directory, capture_output=True, text=True,
            )
        self.assertEqual(result.returncode, 2 if failure else 0, result.stderr)
        if failure:
            self.assertIn(failure, result.stderr)
        return result.stdout

    def windows(self, *args, development="20240101-20250101",
                holdout="20250401-20260101", failure=None):
        return self.run_check("check_windows.py", "--development", development,
                              "--holdout", holdout, *args, failure=failure)

    def timeline(self, csv, failure=None):
        return self.run_check("check_timing.py", "input.csv", csv=csv, failure=failure)

    def test_historical_only_with_adjacent_boundaries(self):
        self.windows(holdout="20250101-20260101")

    def test_original_three_windows_and_prior_intervals(self):
        result = self.windows("--reconciliation", "20250101-20250401",
                              "--used", "20230101-20240101",
                              "--used", "20260101-20270101")
        self.assertIn("2 supplied", result)

    def test_all_window_pairs(self):
        self.windows(holdout="20241231-20260101", failure="development overlaps holdout")
        self.windows("--reconciliation", "20241231-20250301",
                     failure="development overlaps reconciliation")
        self.windows("--reconciliation", "20250201-20250402",
                     failure="holdout overlaps reconciliation")

    def test_development_must_be_earlier(self):
        self.windows(holdout="20210101-20220101", failure="must precede")

    def test_any_partial_prior_exposure_blocks(self):
        self.windows("--used", "20230101-20240101",
                     "--used", "2025-03-31T19:59-04:00/2025-03-31T20:01-04:00",
                     failure="overlaps prior use")

    def test_dst_and_fractional_seconds(self):
        self.windows(development="2025-11-02T01:30-04:00/2025-11-02T01:30-05:00",
                     holdout="2025-11-02T06:30Z/2025-11-02T06:30:00.000001Z")

    def test_invalid_windows(self):
        for value, reason in [
            ("20250229-20250301", "20250229-20250301"),
            ("20250201-20250201", "must precede"),
            ("20250102-20250101", "must precede"),
            ("2025-01-01T12:00/2025-01-02T12:00", "explicit offset"),
            ("2025-01-01T12:00+00:60/2025-01-02T12:00Z", "explicit offset"),
            ("2025-01-01T12:00Z/2025-01-01T13:00+01:00", "must precede"),
            ("202401-202402", "YYYYMMDD"),
        ]:
            with self.subTest(value=value):
                self.windows(holdout=value, failure=reason)

    def test_input_time_including_ties_and_offsets(self):
        self.timeline("available_at,decision_at\n"
                      "2025-01-01T10:00+01:00,2025-01-01T09:00Z\n"
                      "2025-01-01T08:59:59.9Z,2025-01-01T09:00Z\n")

    def test_late_input_flags_affected_row(self):
        self.timeline("available_at,decision_at\n"
                      "2025-01-01T10:00Z,2025-01-01T10:01Z\n"
                      "2025-01-01T10:00:00.01Z,2025-01-01T10:00Z\n",
                      "line 3: an input became available after")

    def test_training_labels_strictly_inside_fold(self):
        header = "available_at,decision_at,outcome_at,evaluation_start\n"
        row = "2025-01-01T09:00Z,2025-01-01T10:00Z,{},2025-01-01T12:00Z\n"
        self.timeline(header + row.format("2025-01-01T11:59Z"))
        self.timeline(header + row.format("2025-01-01T10:00Z"), "must follow")
        for time in ("12:00", "12:01"):
            self.timeline(header + row.format(f"2025-01-01T{time}Z"), "reaches")

    def test_malformed_timeline(self):
        for csv, reason in [
            ("", "unique columns"),
            ("available_at,decision_at,decision_at\n", "unique columns"),
            ("available_at,decision_at\n", "no decisions"),
            ("available_at,decision_at,outcome_at\n", "both"),
            ("available_at,decision_at\nx\n", "column count"),
            ("available_at,decision_at\nx,y\n", "explicit offset"),
        ]:
            with self.subTest(csv=csv):
                self.timeline(csv, reason)


if __name__ == "__main__":
    unittest.main()
