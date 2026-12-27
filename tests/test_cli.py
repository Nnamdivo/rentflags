import json
from pathlib import Path
import subprocess
import sys
import unittest

from rentflags import check


class CliTests(unittest.TestCase):
    def run_cli(self, *args, text=""):
        return subprocess.run(
            [sys.executable, "-m", "rentflags", *args],
            input=text, capture_output=True, text=True, check=True,
        ).stdout

    def test_json_file_matches_public_results_in_order(self):
        path = Path(__file__).resolve().parents[1] / "examples" / "suspicious.txt"
        flags = check(path.read_text(encoding="utf-8"))
        self.assertTrue(flags)
        self.assertEqual(json.loads(self.run_cli("--json", str(path))), [
            dict(id=f.rule.id, title=f.rule.title, matched=f.matched,
                 severity=f.rule.severity, why=f.rule.why)
            for f in flags
        ])

    def test_stdin_without_matches(self):
        text = "Two bedrooms near the library."
        self.assertEqual(json.loads(self.run_cli("--json", text=text)), [])
        self.assertIn("No known warning signs", self.run_cli(text=text))
