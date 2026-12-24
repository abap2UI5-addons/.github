import unittest
from unittest.mock import patch
import sync


class CoreSync(unittest.TestCase):
    def setUp(self):
        self.tag = "1.154.0"
        self.sha = "a" * 40
        self.dep = f'{{"url": "{sync.URL}", // core\n "branch": "1.153.0"}}'

    def test_exact_repository_and_idempotence(self):
        sibling = self.dep.replace(sync.URL, "https://github.com/abap2UI5-addons/ui-toolkit")
        files = {
            "abaplint.jsonc": self.dep + "," + sibling,
            "abaplint-cloud.jsonc": self.dep,
            ".github/abaplint/abap_702.jsonc": self.dep.replace('1.153.0', '1.153.0-702'),
            ".github/scripts/unit.mjs": f'url: "{sync.URL}", ref: "main"',
            "web/pins.json": '{"framework": "' + 'b' * 40 + '"}',
            ".github/upstream.json": '{"abap2UI5":{"url":"' + sync.URL + '","commit":"' + 'b' * 40 + '"}}',
        }
        next_files = sync.changes(files, self.tag, self.sha)
        self.assertEqual(next_files.keys(), files.keys())
        self.assertTrue(next_files["abaplint.jsonc"].endswith(sibling))
        self.assertIn(self.tag + "-702", next_files[".github/abaplint/abap_702.jsonc"])
        self.assertIn(self.sha, next_files["web/pins.json"])
        self.assertEqual(sync.changes(next_files, self.tag, self.sha), {})

    def test_unrelated_pin_and_missing_or_ambiguous_dependency(self):
        self.assertEqual(sync.changes({"web/pins.json": '{"ui5":"1.0"}'}, self.tag, self.sha), {})
        for source in ("{}", self.dep + self.dep):
            with self.assertRaises(ValueError):
                sync.changes({"abaplint.jsonc": source}, self.tag, self.sha)

    def test_no_downgrade_or_prerelease(self):
        for version in ("1.99.0", "1.154.0-rc", "main", "1x154x0"):
            with self.assertRaises(ValueError):
                sync.changes({"abaplint.jsonc": self.dep}, version, self.sha)

    def test_wait_for_both_tags(self):
        responses = [{"tag_name": self.tag, "draft": False, "prerelease": False},
                     {"sha": self.sha}, RuntimeError("702 tag pending")]
        with patch.object(sync, "api", side_effect=responses), patch.object(sync, "propose") as propose:
            with self.assertRaises(RuntimeError):
                sync.sync(True, False)
            propose.assert_not_called()

    def test_merge_requires_success_and_no_blockers(self):
        passed = {"status": "COMPLETED", "conclusion": "SUCCESS"}
        pr = dict(mergeStateStatus="CLEAN", reviewDecision="", statusCheckRollup=[passed])
        self.assertTrue(sync.green(pr))
        for checks in ([], [passed, {"status": "QUEUED"}],
                       [passed, dict(passed, conclusion="FAILURE")]):
            self.assertFalse(sync.green(dict(pr, statusCheckRollup=checks)))
        self.assertFalse(sync.green(dict(pr, reviewDecision="CHANGES_REQUESTED")))

    def test_create_single_pin_pr(self):
        responses = [[], [], {"tree": {"sha": "base"}}, {"sha": "new-tree"},
                     {"sha": "new-head"}, {}, {"html_url": "test PR"}]
        with patch.object(sync, "api", side_effect=responses) as api:
            sync.propose("ui-toolkit", "main", self.sha, {"abaplint.jsonc": self.dep}, self.tag)
            create = api.call_args_list[-1]
            self.assertEqual(create.kwargs["base"], "main")
            self.assertEqual(create.kwargs["head"], "sync/abap2ui5-1.154.0-aaaaaaaaaaaa")
            self.assertEqual(api.call_args_list[-3].kwargs["parents"], [self.sha])

    def test_verify_tree_before_merge(self):
        ref = "refs/heads/sync/abap2ui5-1.154.0-aaaaaaaaaaaa"
        responses = [[], [{"ref": ref, "object": {"sha": "head"}}],
                     [{"number": 7, "state": "open"}],
                     {"tree": {"sha": "expected"}, "parents": [{"sha": self.sha}]},
                     {"files": [{"filename": "abaplint.jsonc"}]},
                     {"tree": {"sha": "base"}}]
        args = ("ui-toolkit", "main", self.sha, {"abaplint.jsonc": self.dep}, self.tag)
        with patch.object(sync, "api", side_effect=responses + [{"sha": "different"}]), \
                patch.object(sync, "run") as run:
            with self.assertRaises(ValueError):
                sync.propose(*args)
            run.assert_not_called()
        status = dict(headRefOid="head", baseRefOid=self.sha, mergeStateStatus="CLEAN",
                      reviewDecision="", statusCheckRollup=[dict(status="COMPLETED", conclusion="SUCCESS")])
        with patch.object(sync, "api", side_effect=responses + [{"sha": "expected"}]), \
                patch.object(sync, "run", return_value=sync.json.dumps(status)) as run:
            sync.propose(*args)
            self.assertEqual(run.call_args.args[1:4], ("pr", "merge", "7"))
            self.assertEqual(run.call_args.args[-2:], ("--match-head-commit", "head"))


class TagSync(unittest.TestCase):
    def setUp(self):
        self.repo = "abap2UI5-addons/ui-toolkit"
        self.core = "1.153.0"
        self.base = "a" * 40
        self.down = "b" * 40

    def plan(self, refs, api):
        with patch.object(sync.git_tags, "refs", return_value=refs):
            return sync.git_tags.plan(self.repo, self.core, self.base, True, api)

    def test_existing_tags_never_move(self):
        fixed = {"refs/tags/1.153.0": "old", "refs/tags/1.153.0-702": "older"}
        with patch.object(sync, "api") as api:
            targets, edits = self.plan(fixed, api)
            self.assertEqual(targets[self.core], "old")
            self.assertEqual(edits, {})
            api.assert_not_called()

    def test_wrong_parent_and_unfinished_downport_block_tagging(self):
        refs = {"refs/heads/702": self.down}
        with patch.object(sync, "api", return_value={"parents": [{"sha": "old"}]}) as api:
            with self.assertRaises(ValueError):
                self.plan(refs, api)
        calls = [{"parents": [{"sha": self.base}]}, {"workflow_runs": []}]
        with patch.object(sync, "api", side_effect=calls) as api:
            with self.assertRaises(ValueError):
                self.plan(refs, api)

    def test_partial_run_uses_refs_api_only(self):
        refs = {"refs/tags/1.153.0": self.base, "refs/heads/702": self.down}
        runs = [dict(head_sha=self.base, name=n, conclusion="success") for n in ("ci", "ci-702")]
        calls = [{"parents": [{"sha": self.base}]}, {"workflow_runs": runs}]
        with patch.object(sync, "api", side_effect=calls) as api:
            _, edits = self.plan(refs, api)
        self.assertEqual(edits, {"1.153.0-702": self.down})
        ref = "refs/tags/1.153.0-702"
        with patch.object(sync, "api", return_value={"ref": ref, "object": {"sha": self.down}}) as api:
            sync.git_tags.create(self.repo, edits, api)
            api.assert_called_once_with(f"repos/{self.repo}/git/refs", ref=ref, sha=self.down)
