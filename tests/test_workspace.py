import os
import runpy
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / "workspace.py"
MANIFEST = runpy.run_path(str(CLI))
SKILLS = set(MANIFEST["SKILLS"])


class StarterTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name).resolve()
        self.home = self.base / "runtime"
        self.home.mkdir()
        (self.home / "auth.json").write_text("synthetic private sentinel", encoding="utf-8")
        self.env = {**os.environ, "HOME": str(self.base), "HERMES_HOME": str(self.home)}
        self.target = self.base / "my workspace"

    def cli(self, *args, script=CLI, ok: bool | int = True):
        result = subprocess.run([sys.executable, str(script), *map(str, args)],
                                cwd=self.base, env=self.env, capture_output=True, text=True, timeout=15)
        self.assertEqual(result.returncode, int(not ok) if isinstance(ok, bool) else ok,
                         result.stdout + result.stderr)
        return result.stdout + result.stderr

    def git(self, *args):
        return subprocess.check_output(["git", "-C", str(self.target), *args], text=True)

    def test_exact_scaffold_and_preview(self):
        preview = self.cli("init", self.target, "--dry-run")
        self.assertFalse(self.target.exists())
        self.cli("init", self.target)
        paths = {p.relative_to(self.target).as_posix() for p in self.target.rglob("*")
                 if p.is_file() and ".git" not in p.relative_to(self.target).parts}
        self.assertEqual({line[2:] for line in preview.splitlines() if line.startswith("+ ")}, paths)
        self.assertEqual(paths, set(MANIFEST["FILES"]))
        self.assertEqual(len(SKILLS), 25)
        for name in MANIFEST["DIRECTORIES"]:
            self.assertIn(f"directory: {name}/", preview)
            self.assertTrue((self.target / name).is_dir())
        self.assertEqual({p.parent.name for p in self.target.glob(".hermes/skills/*/SKILL.md")}, SKILLS)
        self.assertEqual(self.git("rev-parse", "--show-toplevel").strip(), str(self.target))
        self.assertEqual(self.git("remote"), "")
        self.assertFalse((self.target / "auth.json").exists())
        self.assertEqual((self.home / "auth.json").read_text(), "synthetic private sentinel")
        self.cli("doctor", self.target)

    def test_portable_folder_and_chat_prompt(self):
        self.env["PATH"] = ""
        self.target = self.base / "próba workspace"
        self.cli("init", self.target, "--no-git")
        self.assertFalse((self.target / ".git").exists())
        self.cli("doctor", self.target, "--no-git")
        self.assertIn("not its own Git root", self.cli("doctor", self.target, ok=False))
        packet = self.cli("bootstrap", "--skill", "workspace-reels")
        self.assertIn("name: workspace-reels", packet)
        self.assertIn("Do not claim any files were written", packet)
        self.assertIn("Worked example: Short-form reels", packet)
        self.assertNotIn("synthetic private sentinel", packet)
        self.assertNotIn("name: workspace-meta-ads", packet)
        self.assertIn("invalid choice", self.cli("bootstrap", "--skill", "../private", ok=2))

    def test_repeat_preserves_existing_content(self):
        self.cli("init", self.target)
        board = self.target / "TASKS.md"
        board.write_text("my private task", encoding="utf-8")
        self.assertIn("already exists", self.cli("init", self.target, ok=False))
        self.assertEqual(board.read_text(), "my private task")

    def test_missing_file_detected(self):
        self.cli("init", self.target)
        (self.target / "START_HERE.md").unlink()
        self.assertIn("START_HERE.md", self.cli("doctor", self.target, ok=False))
        (self.target / "START_HERE.md").symlink_to(self.home / "auth.json")
        self.assertIn("START_HERE.md", self.cli("doctor", self.target, ok=False))

    def test_local_data_is_ignored(self):
        self.cli("init", self.target)
        names = ["local/private.md", "projects/personal.md", "output/report.md", "memory/FACTS.md",
                 "evidence/check.md", "reports/week.md", "learning/proposal.md", "memory/ACTIVITY.json",
                 "TASKS.md", "ACTIVE_CONTEXT.md", ".env", "nested/auth.json", "AGENTS.override.md",
                 ".hermes/skills/private/SKILL.md", "nested/.hermes/config.yaml"]
        for name in names:
            p = self.target / name
            p.parent.mkdir(parents=True, exist_ok=True)
            p.touch()
        self.assertCountEqual(self.git("check-ignore", *names).splitlines(), names)
        visible = self.git("ls-files", "--others", "--exclude-standard").splitlines()
        self.assertIn("START_HERE.md", visible)
        for name in SKILLS:
            self.assertIn(f".hermes/skills/{name}/SKILL.md", visible)

    def test_refuses_hermes_home_even_through_alias(self):
        alias = self.base / "alias"
        alias.symlink_to(self.home, target_is_directory=True)
        for target in [alias / "nested", self.home / "nested"]:
            self.assertIn("Hermes home", self.cli("init", target, ok=False))
        self.assertFalse((self.home / "nested").exists())

    def test_source_allowlist_and_symlink_refusal(self):
        clone = self.base / "source"
        clone.mkdir()
        shutil.copyfile(CLI, clone / CLI.name)
        shutil.copytree(ROOT / "starter", clone / "starter")
        (clone / "starter" / ".env").write_text("not approved", encoding="utf-8")
        self.cli("init", self.target, script=clone / CLI.name)
        self.assertFalse((self.target / ".env").exists())
        (clone / "starter" / "START_HERE.md").unlink()
        (clone / "starter" / "START_HERE.md").symlink_to(self.home / "auth.json")
        second = self.base / "other-workspace"
        self.assertIn("regular shipped file", self.cli("init", second, script=clone / CLI.name, ok=False))
        self.assertFalse(second.exists())


if __name__ == "__main__":
    unittest.main()
