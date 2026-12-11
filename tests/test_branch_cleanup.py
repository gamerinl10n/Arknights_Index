import unittest
from scripts.cleanup_merged_branches import candidates, cleanup


class CleanupTest(unittest.TestCase):
    def test_only_merged_same_repository_pull_requests(self):
        event = {
            "action": "closed",
            "pull_request": {
                "merged": True,
                "base": {"ref": "master", "repo": {"default_branch": "master"}},
                "head": {
                    "ref": "work",
                    "sha": "a",
                    "repo": {"full_name": "owner/repo"},
                },
            },
        }
        self.assertEqual(
            candidates("pull_request", event, "owner/repo"), [("work", "a", True)]
        )
        event["pull_request"]["base"]["ref"] = "feature"
        self.assertEqual(
            candidates("pull_request", event, "owner/repo"), [("work", "a", False)]
        )
        event["pull_request"]["base"]["ref"] = "master"
        self.assertEqual(candidates("pull_request", event, "other/repo"), [])
        event["pull_request"]["merged"] = False
        self.assertEqual(candidates("pull_request", event, "owner/repo"), [])

    def run_cleanup(
        self,
        protected=False,
        sha="a",
        status="ahead",
        ref="a",
        branch="work",
        default="master",
        merged_pull_request=False,
    ):
        calls = []
        deleted = False

        def api(method, path):
            nonlocal deleted
            calls.append((method, path))
            if method == "DELETE":
                deleted = True
                return None
            if "/branches/master" in path:
                return {"commit": {"sha": "base"}}
            if "/branches/" in path:
                return {"protected": protected, "commit": {"sha": sha}}
            if "/compare/" in path:
                return {"status": status}
            return None if deleted else {"object": {"sha": ref}}

        return (
            cleanup(api, "owner/repo", branch, "a", default, merged_pull_request),
            calls,
        )

    def test_deletes_only_unchanged_contained_ref(self):
        result, calls = self.run_cleanup()
        self.assertEqual(result, "deleted merged branch")
        self.assertEqual(sum(method == "DELETE" for method, _ in calls), 1)
        self.assertEqual(calls[-1][0], "GET")

    def test_default_protected_new_unmerged_and_changed_refs_survive(self):
        for options in (
            {"branch": "master"},
            {"protected": True},
            {"sha": "new"},
            {"status": "diverged"},
            {"status": "behind"},
            {"ref": "new"},
        ):
            with self.subTest(options=options):
                _, calls = self.run_cleanup(**options)
                self.assertFalse(any(method == "DELETE" for method, _ in calls))

    def test_squash_or_rebase_merged_pull_request_ref_is_deleted(self):
        # A squash or rebase merge leaves the head outside master's history.
        for status in ("diverged", "behind"):
            with self.subTest(status=status):
                result, _ = self.run_cleanup(status=status, merged_pull_request=True)
                self.assertEqual(result, "deleted merged branch")

    def test_merged_pull_request_ref_with_new_commits_survives(self):
        for options in ({"sha": "new"}, {"ref": "new"}, {"protected": True}):
            with self.subTest(options=options):
                _, calls = self.run_cleanup(merged_pull_request=True, **options)
                self.assertFalse(any(method == "DELETE" for method, _ in calls))

    def test_missing_refs_are_idempotent(self):
        self.assertEqual(
            cleanup(lambda *args: None, "owner/repo", "work", "a", "master"),
            "already absent",
        )

    def test_bootstrap_requires_default_branch_push(self):
        event = {"ref": "refs/heads/master", "repository": {"default_branch": "master"}}
        bootstrap = candidates("push", event, "owner/repo")
        self.assertEqual(len(bootstrap), 2)
        self.assertTrue(all(not merged for _, _, merged in bootstrap))
        event["ref"] = "refs/heads/unmerged"
        self.assertEqual(candidates("push", event, "owner/repo"), [])
