import io
import unittest
from unittest.mock import Mock, patch
from urllib.error import HTTPError
import runtime_gate as gate
import sync


class RuntimeTests(unittest.TestCase):
    def test_registry(self):
        with patch.object(gate, "urlopen") as get:
            get.side_effect = HTTPError("", 404, "", None, None)
            self.assertFalse(gate.available("1.154.0"))
            get.side_effect = HTTPError("", 503, "", None, None)
            with self.assertRaises(ValueError):
                gate.available("1.154.0")
            get.side_effect = None
            get.return_value = io.BytesIO(b'{"name":"@abap2ui5/node-runtime","version":"1.154.0","dist":{"tarball":"url"}}')
            self.assertTrue(gate.available("1.154.0"))

    def test_isolated_wait(self):
        rows = [dict(repo=n, core="1.153.0", branch="main") for n in (gate.CONSUMER, "ui-toolkit")]
        with patch.object(sync, "release", return_value=("1.154.0", {"1.154.0": "a"*40})), \
                patch.object(sync.json, "loads", return_value=rows), patch.object(sync, "sources", return_value=("sha", {})), \
                patch.object(sync, "changes", return_value={"pin":"new"}), patch.object(gate, "available", return_value=False), \
                patch.object(sync, "propose") as propose:
            sync.sync(True, False)
            propose.assert_called_once_with("ui-toolkit", "main", "sha", {"pin":"new"}, "1.154.0")

    def test_retry_is_scoped(self):
        job = dict(path=".github/workflows/report2ui5.yaml", event="pull_request", head_branch="sync/test",
                   head_sha="sha", head_repository={"full_name":"org/repo"}, conclusion="failure",
                   status="completed", run_attempt=1, id=12)
        def attempt(log, **changes):
            api = Mock(return_value={"workflow_runs":[dict(job, **changes)]})
            run = Mock(return_value=log)
            result = gate.retry("org/repo", "sync/test", "sha", "1.154.0", api, run)
            if result:
                run.assert_called_with("gh", "run", "rerun", "12", "-R", "org/repo", "--failed")
            else:
                self.assertLessEqual(run.call_count, 1)
            return result
        error = "npm error notarget No matching version found for @abap2ui5/node-runtime@1.154.0."
        self.assertEqual(attempt(error), "12")
        for change in (dict(run_attempt=3), dict(head_sha="other"), dict(head_repository=None),
                       dict(event="push"), dict(path="other"), dict(head_branch="other")):
            self.assertIsNone(attempt(error, **change))
        for log in ("test failed", error[:-1]+"1", error[:-1]+"-rc"):
            self.assertIsNone(attempt(log))
