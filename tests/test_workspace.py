import json
import os
import runpy
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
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
        self.assertEqual(paths, set(MANIFEST["FILES"]) | {MANIFEST["MANIFEST"]})
        self.assertEqual(len(SKILLS), 36)
        for name in MANIFEST["DIRECTORIES"]:
            self.assertIn(f"directory: {name}/", preview)
            self.assertTrue((self.target / name).is_dir())
        self.assertEqual({p.parent.name for p in self.target.glob(".agents/skills/*/SKILL.md")}, SKILLS)
        self.assertEqual(Path(self.git("rev-parse", "--show-toplevel").strip()).resolve(), self.target.resolve())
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
                 ".hermes/skills/private/SKILL.md", "nested/.hermes/config.yaml",
                 ".agents/skills/private/SKILL.md", ".claude/settings.local.json", "CLAUDE.local.md",
                 ".workspace/incoming/GUIDE.md"]
        for name in names:
            p = self.target / name
            p.parent.mkdir(parents=True, exist_ok=True)
            p.touch()
        self.assertCountEqual(self.git("check-ignore", *names).splitlines(), names)
        visible = self.git("ls-files", "--others", "--exclude-standard").splitlines()
        self.assertIn("START_HERE.md", visible)
        for name in SKILLS:
            self.assertIn(f".agents/skills/{name}/SKILL.md", visible)
        for name in ("AGENTS.md", "CLAUDE.md", ".workspace/manifest.json"):
            self.assertIn(name, visible)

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

    def test_claude_mirror_and_tracked_memory(self):
        self.cli("init", self.target, "--claude", "--track-memory")
        for name in SKILLS:
            a = self.target / ".agents/skills" / name / "SKILL.md"
            self.assertEqual(a.read_bytes(), (self.target / ".claude/skills" / name / "SKILL.md").read_bytes())
        (self.target / "TASKS.md").write_text("tracked", encoding="utf-8")
        self.assertNotIn("TASKS.md", self.git("ls-files", "--ignored", "--others", "--exclude-standard"))
        self.assertIn(".claude/skills/workspace-verify/SKILL.md",
                      self.git("ls-files", "--others", "--exclude-standard"))
        self.cli("doctor", self.target)

    def test_upgrade_keeps_user_edits(self):
        self.cli("init", self.target)
        board, guide = self.target / "TASKS.md", self.target / "GUIDE.md"
        board.write_text("my private task", encoding="utf-8")
        guide.write_text("my own guide", encoding="utf-8")
        (self.target / "AGENTS.md").unlink()
        # Simulate an older release: START_HERE.md is untouched but out of date.
        (self.target / "START_HERE.md").write_text("old", encoding="utf-8")
        manifest = self.target / MANIFEST["MANIFEST"]
        data = json.loads(manifest.read_text())
        data["version"], data["files"]["START_HERE.md"] = "1.9.0", MANIFEST["digest"](b"old")
        manifest.write_text(json.dumps(data))
        preview = self.cli("upgrade", self.target, "--dry-run")
        self.assertIn("+ add: AGENTS.md", preview)
        self.assertIn("~ update: START_HERE.md", preview)
        self.assertIn("changed locally, kept: GUIDE.md", preview)
        self.assertFalse((self.target / "AGENTS.md").exists())
        victim = self.home / "auth.json"
        (self.target / "START_HERE.md.tmp-workspace").symlink_to(victim)
        self.cli("upgrade", self.target)
        self.assertEqual(victim.read_text(), "synthetic private sentinel")
        self.assertEqual(board.read_text(), "my private task")
        self.assertEqual(guide.read_text(), "my own guide")
        self.assertTrue((self.target / ".workspace/incoming/GUIDE.md").is_file())
        self.assertEqual((self.target / "START_HERE.md").read_bytes(),
                         (ROOT / "starter/START_HERE.md").read_bytes())
        again = self.cli("upgrade", self.target, "--dry-run")
        self.assertNotIn("update:", again)
        self.assertNotIn("add:", again)

    def test_upgrade_fails_cleanly_for_invalid_manifest(self):
        self.cli("init", self.target, "--no-git")
        manifest = self.target / MANIFEST["MANIFEST"]
        good = json.loads(manifest.read_bytes())
        guide = self.target / "GUIDE.md"
        guide.unlink()  # a successful upgrade would restore this file
        for invalid in ([], {"options": {}, "files": {}},
                        {**good, "options": {"track_memory": "false"}},
                        {**good, "files": {"GUIDE.md": False}}):
            with self.subTest(invalid_type=type(invalid).__name__):
                manifest.write_text(json.dumps(invalid), encoding="utf-8")
                for command in ("doctor", "upgrade"):
                    result = self.cli(command, self.target, ok=False)
                    self.assertIn("restore or repair", result)
                    self.assertNotIn("Traceback", result)
                self.assertEqual(json.loads(manifest.read_bytes()), invalid)
                self.assertFalse(guide.exists())

    def test_walk_prunes_ignored_directories(self):
        walk = runpy.run_path(str(ROOT / "starter/tools/check.py"))
        hidden = self.base / "projects" / "demo" / "node_modules"
        (hidden / "pkg" / "docs").mkdir(parents=True)
        (hidden / "pkg" / "docs" / "ignored.md").touch()
        visible = self.base / "projects" / "demo" / "brief.md"
        visible.touch()
        scandir = os.scandir
        visited = []

        def observe(directory):
            visited.append(Path(directory))
            return scandir(directory)

        with patch("os.scandir", observe):
            self.assertEqual(list(walk["markdown_files"](self.base)), [visible])
        self.assertFalse(any(path.is_relative_to(hidden) for path in visited))

    def test_doctor_flags_secrets_and_bad_skills(self):
        self.cli("init", self.target)
        leak = self.target / "projects" / "notes.md"
        leak.write_text("key: sk-ant-" + "a" * 30, encoding="utf-8")
        out = self.cli("doctor", self.target, ok=False)
        self.assertIn("projects/notes.md", out)
        self.assertNotIn("a" * 30, out)
        leak.unlink()
        skill = self.target / ".agents/skills/workspace-seo/SKILL.md"
        skill.write_text(skill.read_text().replace("name: workspace-seo", "name: Workspace_SEO"))
        self.assertIn("workspace-seo: name", self.cli("doctor", self.target, ok=False))

    def test_gemini_pointer_and_upgrade_adds_it(self):
        self.cli("init", self.target)
        self.assertFalse((self.target / "GEMINI.md").exists())
        self.assertIn("+ add: GEMINI.md", self.cli("upgrade", self.target, "--gemini"))
        self.assertEqual((self.target / "GEMINI.md").read_text(), "@./AGENTS.md\n")
        self.assertNotIn("GEMINI.md", self.cli("upgrade", self.target, "--dry-run"))

    def test_walk_check_and_index_tools(self):
        self.cli("init", self.target)
        tool = self.target / "tools" / "check.py"
        self.assertIn("every link and contract input resolves", self.cli(script=tool))
        project = self.target / "projects" / "acme"
        (project / "notes").mkdir(parents=True)
        (project / "CONTEXT.md").write_text(
            "# acme - weekly posts\nstatus: active\n\n## Inputs\n"
            "- Working (this run): `projects/acme/brief.md`\n"
            "- Reference (every run): `projects/acme/reference/voice.md`\n", encoding="utf-8")
        (project / "notes" / "a.md").write_text("---\ndescription: Pricing\n---\n# Price list\n[x](gone.md)\n",
                                                encoding="utf-8")
        (self.target / "evidence" / "T-1").mkdir(parents=True)
        (self.target / "evidence" / "T-1" / "verify.md").write_text("fail: CTA missing\n", encoding="utf-8")
        out = self.cli(script=tool, ok=False)
        self.assertIn("input projects/acme/reference/voice.md", out)
        self.assertNotIn("brief.md", out)  # this run's input may not exist yet
        self.assertIn("link gone.md", out)
        self.assertIn("T-1: fail: CTA missing", out)
        self.assertIn("walk test:", self.cli("doctor", self.target))
        (project / "notes" / "Status only.md").write_text("---\nstatus: active\n---\n# Solo\n", encoding="utf-8")
        victim = self.home / "auth.json"
        (self.target / "projects" / "_index.md").symlink_to(victim)
        out = self.cli("projects/acme/notes", "projects", script=self.target / "tools" / "index.py")
        self.assertIn("refusing to replace", out)
        self.assertEqual(victim.read_text(), "synthetic private sentinel")
        (self.target / "projects" / "_index.md").unlink()
        self.cli("projects", script=self.target / "tools" / "index.py")
        notes_index = (project / "notes" / "_index.md").read_text()
        self.assertIn("- [Solo](Status%20only.md) (active)", notes_index)
        self.assertIn("- [Price list](a.md) - Pricing", (project / "notes" / "_index.md").read_text())
        self.assertIn("(acme/CONTEXT.md) - acme - weekly posts (active)",
                      (self.target / "projects" / "_index.md").read_text())

    def test_bundled_skills_pass_spec_check(self):
        self.assertIn("36 skills", self.cli("check-skills"))


if __name__ == "__main__":
    unittest.main()
