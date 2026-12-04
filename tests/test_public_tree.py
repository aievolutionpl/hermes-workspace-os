import re
import subprocess
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit

import runpy

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = runpy.run_path(str(ROOT / "workspace.py"))
FILES, SKILLS = MANIFEST["FILES"], MANIFEST["SKILLS"]
ROOT_FILES = {
    ".gitignore", "LICENSE", "README.md", "README.pl.md",
    "CONTRIBUTING.md", "SECURITY.md", "docs/audit-and-roadmap.md", "docs/skill-catalog.md", "workspace.py",
    "tests/test_public_tree.py", "tests/test_workspace.py", "tests/test_review.py",
    "assets/workspace-banner.png", "assets/workspace-map.png", "assets/first-task-flow.png", "assets/workspace-anatomy.png", "assets/skills-stack.png",
}


class PublicTreeTests(unittest.TestCase):
    def test_git_index_contains_only_reviewable_project_assets(self):
        entries = subprocess.check_output(["git", "ls-files", "--stage", "-z"], cwd=ROOT)
        actual = set()
        for entry in entries.decode().split("\0"):
            if not entry:
                continue
            info, name = entry.split("\t", 1)
            self.assertTrue(info.startswith(("100644 ", "100755 ")), f"not a regular Git file: {name}")
            actual.add(name)
        self.assertEqual(actual, ROOT_FILES | {f"starter/{name}" for name in FILES})

    def test_local_markdown_links(self):
        shipped = [ROOT / name for name in ROOT_FILES] + [ROOT / "starter" / name for name in FILES]
        for src in (p for p in shipped if p.suffix == ".md"):
            for ref in re.findall(r"\]\(([^)]+)\)", src.read_text(encoding="utf-8")):
                url = urlsplit(ref)
                if url.scheme or url.netloc or not url.path:
                    continue
                with self.subTest(file=src.relative_to(ROOT), target=ref):
                    dest = (src.parent / unquote(url.path)).resolve()
                    self.assertTrue(dest.is_relative_to(ROOT) and dest.exists())

    def test_skill_names_and_attribution(self):
        for name in SKILLS:
            folder = ROOT / "starter" / ".hermes" / "skills" / name
            text = (folder / "SKILL.md").read_text(encoding="utf-8")
            self.assertRegex(text, rf"\A---\nname: {name}\ndescription: \"[^\n]+\"\nlicense: MIT\n")
            self.assertIn("(references/example.md)", text)
            self.assertEqual((folder / "LICENSE").read_bytes(), (ROOT / "LICENSE").read_bytes())
