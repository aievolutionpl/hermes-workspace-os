import json
import runpy
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ROUTER = ROOT / "starter" / "tools" / "route.py"
API = runpy.run_path(str(ROUTER))
MANIFEST = runpy.run_path(str(ROOT / "workspace.py"))
route = API["route"]


class RouterTests(unittest.TestCase):
    def test_all_bundled_skills_and_sequences(self):
        names = set(MANIFEST["SKILLS"])
        self.assertEqual(API["SKILLS"], names)
        for name in names:
            result = route("", skill=name)
            self.assertEqual(result["status"], "explicit")
            self.assertEqual(result["primary"], name)
            self.assertEqual(result["next_skill"], name)
            self.assertTrue(set(result["route"]).issubset(names))
            self.assertEqual(len(set(result["route"])), len(result["route"]))

    def test_bilingual_routes(self):
        cases = {
            "Przygotuj Meta Ads dla klienta": "meta-ads",
            "Prepare Meta ads for a client": "meta-ads",
            "Napisz post na Facebooka": "social-content",
            "Write a social media post": "social-content",
            "Humanize this draft": "humanizer",
            "Przeredaguj tekst": "humanizer",
            "Dopracuj ten projekt": "improve",
            "Review the graphic": "visual-qa",
            "Sprawdź jakość grafiki": "visual-qa",
            "Zrób grafikę reklamową": "ad-creative",
            "Zrób rolkę": "reels",
            "Utwórz company brain": "company-brain",
            "Napraw błąd": "build",
            "Wznów projekt": "continuity",
            "Znajdź skille": "skill-scout",
            "Meta Ads ad creative": "meta-ads",
            "Create a weekly report": "report",
        }
        for brief, skill in cases.items():
            with self.subTest(brief=brief):
                result = route(brief)
                self.assertEqual(result["status"], "matched")
                self.assertEqual(result["primary"], "workspace-" + skill)

    def test_operations_briefs_route_to_the_requested_deliverable(self):
        cases = {
            "Assess campaign performance": "campaign-measurement",
            "Przeanalizuj wyniki kampanii": "campaign-measurement",
            "Weekly report on Meta Ads performance": "campaign-measurement",
            "Porównaj koszt pozyskania w Meta Ads": "campaign-measurement",
            "Diagnose a failing CI job": "ci-triage",
            "Zdiagnozuj błąd CI": "ci-triage",
            "Ustal priorytety backlogu": "backlog-triage",
            "Prioritise the backlog for this week": "backlog-triage",
            "Plan a new campaign": "marketing",
            "Zaplanuj kampanię": "marketing",
            "Fix a bug in the app": "build",
            "Create a weekly report": "report",
        }
        for brief, skill in cases.items():
            with self.subTest(brief=brief):
                result = route(brief)
                self.assertEqual(result["status"], "matched")
                self.assertEqual(result["primary"], "workspace-" + skill)
        self.assertEqual(route("Compare campaign results", client=True)["next_skill"],
                         "workspace-campaign-measurement")

    def test_meta_creative_precedence_only_resolves_the_known_pair(self):
        self.assertEqual(route("Meta Ads ad creative")["primary"], "workspace-meta-ads")
        tied = route("SEO and Meta Ads ad creative")
        self.assertEqual(tied["status"], "ambiguous")
        self.assertIsNone(tied["next_skill"])
        self.assertIn("workspace-seo", tied["candidates"])

    def test_client_preflight(self):
        self.assertEqual(route("Meta Ads", client=True)["route"], [
            "workspace-company-brain", "workspace-meta-ads", "workspace-ad-creative",
            "workspace-visual-qa", "workspace-verify", "workspace-handoff",
        ])
        self.assertEqual(route("Meta Ads")["next_skill"], "workspace-meta-ads")
        self.assertEqual(route("Company Brain", client=True)["route"].count("workspace-company-brain"), 1)

    def test_fallbacks_and_explicit_choice(self):
        ambiguous = route("SEO and Meta Ads")
        self.assertEqual(ambiguous["status"], "ambiguous")
        self.assertIsNone(ambiguous["next_skill"])
        self.assertEqual(ambiguous["route"], [])
        self.assertEqual(route("What is 2+2?")["status"], "no_match")
        self.assertEqual(route("Meta Ads", skill="workspace-docs")["next_skill"], "workspace-docs")
        with self.assertRaises(ValueError):
            route("", skill="../private")
        with self.assertRaises(ValueError):
            route("x" * (API["MAX_BRIEF"] + 1))

    def test_readonly_cli_and_privacy(self):
        with tempfile.TemporaryDirectory() as temp:
            cwd = Path(temp)
            marker = "FICTITIOUS-NOT-FOR-OUTPUT"
            result = subprocess.run(
                [sys.executable, str(ROUTER), "--stdin", "--json", "--client"],
                input=("Przygotuj Meta Ads " + marker).encode("utf-8"),
                cwd=cwd, capture_output=True, check=True, timeout=10,
            )
            self.assertNotIn(marker.encode(), result.stdout)
            self.assertEqual(json.loads(result.stdout)["next_skill"], "workspace-company-brain")
            self.assertTrue(json.loads(result.stdout)["advisory_only"])
            self.assertEqual(list(cwd.iterdir()), [])
            bad = subprocess.run(
                [sys.executable, str(ROUTER), "--skill", "../private"],
                cwd=cwd, capture_output=True, timeout=10,
            )
            self.assertEqual(bad.returncode, 2)

    def test_generated_workspace(self):
        with tempfile.TemporaryDirectory() as temp:
            dest = Path(temp) / "generated"
            subprocess.run([sys.executable, str(ROOT / "workspace.py"), "init", str(dest), "--no-git"],
                           capture_output=True, check=True, timeout=15)
            result = subprocess.run(
                [sys.executable, str(dest / "tools" / "route.py"), "Napisz post na Facebooka", "--json"],
                cwd=dest, capture_output=True, check=True, timeout=10,
            )
            self.assertEqual(json.loads(result.stdout)["next_skill"], "workspace-social-content")
            self.assertIn("tools/route.py", (dest / "AGENTS.md").read_text(encoding="utf-8"))
            self.assertTrue((dest / ".agents" / "skills" / "workspace-router" / "SKILL.md").is_file())


if __name__ == "__main__":
    unittest.main()
