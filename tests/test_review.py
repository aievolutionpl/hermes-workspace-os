import json

import subprocess
import sys
import unittest

import test_workspace


class ReviewTests(unittest.TestCase):
    def setUp(self):
        setup = test_workspace.StarterTests()
        setup.setUp()
        self.addCleanup(setup.doCleanups)
        self.root = setup.target
        setup.cli("init", self.root)
        (self.root / "evidence").mkdir()
        for name in ("first", "second"):
            (self.root / "evidence" / f"{name}.md").write_text("Fictional evidence\n")
        self.log = self.root / "memory/ACTIVITY.json"

    def preview(self, mode, *args, ok=True, through="2030-04-07"):
        result = subprocess.run([sys.executable, str(self.root / "tools/review.py"), mode,
                                 "--through", through, *args], cwd=self.root.parent,
                                capture_output=True, text=True, timeout=10)
        self.assertEqual(result.returncode, 0 if ok else 1, result.stdout + result.stderr)
        return result.stdout if ok else result.stderr

    def row(self, task, evidence="evidence/first.md", **fields):
        row = {"date": "2030-04-07", "task": task, "evidence": evidence, "state": "done",
               "lesson": "confirm-owner", "summary": "Fictional result"}
        return {**row, **fields}

    def test_demo_windows_and_no_writes(self):
        def snapshot():
            return {p.relative_to(self.root): p.read_bytes() for p in self.root.rglob("*") if p.is_file()}

        before = snapshot()
        daily = self.preview("daily", "--demo")
        self.assertIn("GARDEN-2", daily)
        self.assertIn("LIBRARY-1", daily)
        self.assertNotIn("GARDEN-1", daily)
        weekly = self.preview("weekly", "--demo")
        self.assertIn("done=1, blocked=1, in-progress=1", weekly)
        self.assertIn("GARDEN-1 [done]", weekly)
        self.assertNotIn("GARDEN-1 [blocked]", weekly)
        dream = self.preview("dreaming", "--demo")
        self.assertIn("verify-owner: GARDEN-1:", dream)
        self.assertIn("LIBRARY-1:", dream)
        self.assertNotIn("check-contrast", dream)
        self.assertEqual(before, snapshot())

    def test_independent_evidence_and_time_window(self):
        rows = [self.row("TASK-1"), self.row("TASK-2"),
                self.row("TASK-1", "evidence/second.md", date="2030-03-08"),
                self.row("TASK-3", "evidence/second.md", date="2030-04-08")]
        self.log.write_text(json.dumps(rows))
        self.assertIn("No lesson has distinct evidence", self.preview("dreaming"))
        self.assertIn("No entries", self.preview("weekly", through="2030-03-01"))
        self.assertIn("confirm-owner:", self.preview("dreaming", through="2030-04-08"))

    def test_rejects_bad_journal_and_references(self):
        self.log.write_text('{"not": "an array"}')
        self.assertIn("JSON array", self.preview("daily", ok=False))
        for rows, reason in [([self.row("A")] * 2, "duplicate day and task"),
                             ([self.row("A", "evidence/../START_HERE.md")], "expected a Markdown"),
                             ([self.row("A", "evidence/missing.md")], "expected a regular file"),
                             ([self.row("A", summary="bad\nentry")], "printable characters")]:
            with self.subTest(reason=reason):
                self.log.write_text(json.dumps(rows))
                self.assertIn(reason, self.preview("daily", ok=False))

    def test_no_symlink_to_external_evidence_or_journal(self):
        external = self.root.parent / "unrelated.md"
        external.write_text("synthetic private marker")
        link = self.root / "evidence/here.md"
        try:
            link.symlink_to(external)
        except OSError as exc:
            self.skipTest(f"symlinks unavailable: {exc}")
        self.log.write_text(json.dumps([self.row("A", "evidence/here.md")]))
        self.assertIn("symlink not allowed: evidence/here.md", self.preview("daily", ok=False))
        self.log.unlink()
        self.log.symlink_to(external)
        self.assertIn("symlink not allowed: memory/ACTIVITY.json", self.preview("daily", ok=False))