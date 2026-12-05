import re
import subprocess
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import unquote, urlsplit

import runpy

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = runpy.run_path(str(ROOT / "workspace.py"))
FILES, SKILLS = MANIFEST["FILES"], MANIFEST["SKILLS"]
ROOT_FILES = {
    ".gitignore", ".gitattributes", "LICENSE", "README.md", "README.pl.md", "AGENTS.md", "CHANGELOG.md",
    "CONTRIBUTING.md", "SECURITY.md", "docs/audit-and-roadmap.md", "docs/skill-catalog.md", "workspace.py",
    "history/1.x.json", "scripts/check_links.py",
    ".github/workflows/ci.yml", ".github/workflows/links.yml", ".github/workflows/release.yml",
    "tests/test_public_tree.py", "tests/test_workspace.py", "tests/test_review.py", "tests/test_router.py",
    "assets/workspace-banner.webp", "assets/workspace-map.webp", "assets/first-task-flow.webp",
    "assets/workspace-anatomy.webp", "assets/skills-stack.webp",
    "assets/readme/hero.webp",
    "assets/readme/architecture-en.svg",
    "assets/readme/work-loop-en.svg",
    "assets/readme/skills-en.svg",
    "assets/readme/memory-en.svg",
    "assets/readme/architecture-pl.svg",
    "assets/readme/work-loop-pl.svg",
    "assets/readme/skills-pl.svg",
    "assets/readme/memory-pl.svg",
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

    def test_readme_visual_assets(self):
        svg_ns = "{http://www.w3.org/2000/svg}"
        referenced = set()
        for doc, lang in (("README.md", "en"), ("README.pl.md", "pl")):
            text = (ROOT / doc).read_text(encoding="utf-8")
            images = re.findall(r'<img src="(assets/readme/[^"]+\.(?:svg|webp))" alt="([^"]+)"', text)
            self.assertEqual(len(images), 5, doc)
            self.assertEqual(images[0][0], "assets/readme/hero.webp", doc)
            for path, alt in images:
                with self.subTest(doc=doc, path=path):
                    self.assertIn(path, ROOT_FILES)
                    self.assertTrue(alt.strip())
                    if path.endswith(".webp"):
                        continue
                    self.assertTrue(path.endswith(f"-{lang}.svg"))
                    root = ET.parse(ROOT / path).getroot()
                    self.assertEqual(root.tag, svg_ns + "svg")
                    self.assertTrue(root.get("viewBox"))
                    self.assertTrue(root.findtext(svg_ns + "title"))
                    referenced.add(path)
        self.assertEqual(referenced, {p for p in ROOT_FILES if p.endswith(".svg")})

    def test_skill_names_and_attribution(self):
        for name in SKILLS:
            folder = ROOT / "starter" / ".agents" / "skills" / name
            text = (folder / "SKILL.md").read_text(encoding="utf-8")
            self.assertRegex(text, rf"\A---\nname: {name}\ndescription: \"[^\n]+\"\nlicense: MIT\n")
            self.assertIn("author: AI Evolution Polska and contributors", text)
            self.assertIn("source: https://github.com/aievolutionpl/agent-workspace", text)
            self.assertIn("(references/example.md)", text)
            self.assertEqual((folder / "LICENSE").read_bytes(), (ROOT / "LICENSE").read_bytes())

    def test_docs_list_every_skill(self):
        for doc in ("starter/SKILL_MAP.md", "README.md", "README.pl.md"):
            text = (ROOT / doc).read_text(encoding="utf-8")
            for name in SKILLS:
                with self.subTest(doc=doc, skill=name):
                    self.assertIn(f"`{name}`", text)
            if doc.startswith("README"):
                self.assertRegex(text, rf"## {len(SKILLS)} skill")

    def test_no_stale_repository_name(self):
        old = "hermes-workspace" + "-os"
        for name in ROOT_FILES | {f"starter/{n}" for n in FILES}:
            if name.endswith((".md", ".py", ".yml")) and name != "docs/audit-and-roadmap.md":
                with self.subTest(file=name):
                    self.assertNotIn(old, (ROOT / name).read_text(encoding="utf-8"))
