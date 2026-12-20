import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class EntrypointTests(unittest.TestCase):
    def test_legacy_cli(self):
        with tempfile.TemporaryDirectory() as directory:
            db = str(Path(directory) / "tickets.sqlite")
            result = subprocess.run([sys.executable, "onboard.py", "--db", db, "new", "T1", "tech-a"], capture_output=True, text=True, check=True)
            self.assertIn("T1", result.stdout)

    def test_legacy_import(self):
        from onboard import create
        from onboarding.workflow import create as implementation
        self.assertIs(create, implementation)
