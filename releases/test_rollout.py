import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import sync


class RolloutTests(unittest.TestCase):
    def test_summary_survives_partial_failure(self):
        def partial(apply, audit, report):
            report.target = "1.154.0"
            report.matrix = "Recorded 1.153.0"
            report.states = {"abap-cloud-gui": "Waiting for npm", "ui-toolkit": "Tagged · 1.154.0"}
            raise RuntimeError("interrupted")

        with tempfile.TemporaryDirectory() as folder:
            dest = Path(folder) / "summary"
            with patch.dict(os.environ, GITHUB_STEP_SUMMARY=str(dest)), patch.object(sync, "reconcile", partial):
                with self.assertRaises(RuntimeError):
                    sync.sync(True, False, publish=True)
            text = dest.read_text()
            for item in ("1/2", "1.154.0", "Recorded 1.153.0", "Waiting for npm", "ui-toolkit/actions"):
                self.assertIn(item, text)

    def test_idle_poll_does_not_claim_verified_tags(self):
        report = sync.Report()
        with patch.object(sync, "release", return_value=("1.153.0", {"1.153.0": "a"*40})), \
                patch.object(sync, "sources") as sources, patch.object(sync.json, "loads", return_value=[
                    {"repo":"ui-toolkit", "core":"1.153.0"}]):
            sync.reconcile(True, False, report)
            sources.assert_not_called()
            self.assertIn("run an audit", report.text())
            self.assertNotIn("verified tag targets", report.text())
