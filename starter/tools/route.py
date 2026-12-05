"""Recommend bundled workspace skills without executing them or saving the brief."""
import argparse
import json
import re
import sys
import unicodedata

MAX_BRIEF = 4096
# Weight, normalized EN/PL signals, proposed sequential route.
RULES = {
    "humanizer": (4, r"\b(?:humaniz\w*|humanis\w*|anti[- ]slop|przeredag\w*|odrobotyz\w*|less ai[- ]written|brzmi\w* jak ai|naturaln\w* (tekst|jezyk)|popraw styl (tekstu|posta))\b", "humanizer verify"),
    "improve": (2, r"\b(?:dopracuj|ulepsz\w*|improv\w*|polish (this|the)|audit (this|the|an?) (project|repo|website|artifact)|audyt\w* (projekt\w*|repo\w*))\b", "improve"),
    "ad-creative": (4, r"\b(?:ad creative|ad visuals?|ad graphics?|advertising visuals?|meta ads designer|grafik\w* reklamow\w*|kreacj\w* reklamow\w*|baner\w* reklamow\w*)\b", "ad-creative visual-qa verify handoff"),
    "social-content": (4, r"\b(?:social (media )?posts?|social content|linkedin post|facebook post|instagram captions?|carousel\w*|karuzel\w*|post\w* na (facebook\w*|instagram\w*|linkedin\w*|grup\w*)|napisz (mi )?post\w*|content calendar|kalendarz tresci)\b", "social-content humanizer verify handoff"),
    "visual-qa": (5, r"\b(?:visual qa|visual (review|audit|check)|review (the |this )?(image|graphic|screenshot|visual|banner)|sprawdz\w* (jakosc |czytelnosc )?(grafik\w*|obraz\w*|baner\w*|infografik\w*)|audyt wizualn\w*)\b", "visual-qa verify"),
    "meta-ads": (4, r"\b(?:meta ads|facebook ads|instagram ads|reklam\w* (meta|na facebook\w*|na instagram\w*)|ad set|ab test ads|test reklam\w*)\b", "meta-ads ad-creative visual-qa verify handoff"),
    "company-brain": (4, r"\b(?:company brain|brand brain|brand memory|baza wiedzy o firmie|wiedza o marce|profil firmy|brand context|kontekst marki)\b", "company-brain verify handoff"),
    "reels": (4, r"\b(?:reels?|rolk\w*|shorts|short[- ]form video|vertical video|motion video|storyboard|video script|scenariusz (filmu|rolki))\b", "reels visual-qa verify handoff"),
    "seo": (4, r"\b(?:seo|geo audit|search visibility|search console|pozycjon\w*|widocznosc w wyszukiw\w*)\b", "seo verify handoff"),
    "campaign-measurement": (
        5,
        r"\b(?:campaign (?:measurement|performance|results|tracking)|(?:measure|compare) campaign results|"
        r"(?:meta ads|paid ads?) (?:results|performance|tracking)|(?:wynik\w*|pomiar\w*|skutecznosc\w*|efektywnosc\w*) (?:tej |naszej )?(?:kampanii|reklam)|"
        r"koszt pozyskania|cost per (?:lead|signup|acquisition)|utm (?:tags?|tracking)|tagi utm)\b",
        "campaign-measurement verify handoff",
    ),
    "ci-triage": (
        5,
        r"\b(?:ci (?:triage|failure\w*|job failed|is (?:red|failing)|failed)|(?:failing|failed|broken|red) ci|"
        r"failing (?:workflow|pipeline)|github actions (?:failed|failure)|workflow (?:run )?(?:fails|failed|failure)|(?:blad|awari\w*|problem) (?:w |z )?ci|"
        r"czerwon\w* ci|ci (?:nie przechodzi|nie przeszlo|padlo)|nieudany (?:build|workflow))\b",
        "ci-triage verify handoff",
    ),
    "backlog-triage": (
        4,
        r"\b(?:backlog (?:triage|refinement|priorit\w*)|(?:prioriti[sz]\w*|rank|triage) (?:the |our )?backlog|"
        r"weekly priorities|priorytet\w* (?:na tydzien|tygodnia|backlog\w*|zadan)|"
        r"(?:uporzadkuj|uszereguj) (?:ten )?backlog)\b",
        "backlog-triage handoff",
    ),
    "marketing": (2, r"\b(?:marketing strategy|marketing plan|campaign strategy|strategia marketingowa|kampani\w*|campaign|positioning|funnel|lejek)\b", "marketing humanizer verify handoff"),
    "design": (2, r"\b(?:ui|ux|redesign|landing page|design system|dashboard design|projekt\w* (interfejs\w*|stron\w*)|zaprojektuj|design\w* (a |the )?(site|page|app|interface))\b", "design visual-qa verify handoff"),
    "build": (2, r"\b(?:implement\w*|wdroz\w*|zbuduj|build (a |the )?(feature|app|website|page)|fix (a |the )?bug|napraw\w* blad|napraw\w* kod|refactor\w*|refaktoryz\w*)\b", "build verify handoff"),
    "research": (2, r"\b(?:research\w*|zbadaj|porownaj zrodl\w*|znajdz zrodl\w*|find sources|fact finding)\b", "research verify handoff"),
    "docs": (3, r"\b(?:readme|documentation|dokumentacj\w*|instrukcj\w*|user guide|tutorial guide|how[- ]to guide)\b", "docs humanizer verify handoff"),
    "git-review": (4, r"\b(?:code review|review (the )?(pr|pull request|diff|code)|pr review|przeglad kodu|audyt kodu|przeglad zmian)\b", "git-review verify"),
    "verify": (2, r"\b(?:verify|verification|validate (the )?(result|output)|test results|zweryfik\w*|weryfik\w*|sprawdz (testy|wynik|rezultat))\b", "verify"),
    "handoff": (4, r"\b(?:handoff|hand[- ]off|przekaz\w* (prace|zadanie|projekt)|przekazanie pracy|zakoncz sesj\w*)\b", "handoff"),
    "continuity": (4, r"\b(?:resume|continue (the )?(project|task)|kontynu\w*|wznow\w*|nowa sesja|new session|new chat|inny agent)\b", "continuity"),
    "coordinate": (3, r"\b(?:multi[- ]agent|coordinate|koordyn\w*|wielu agentow|podziel zadania|assign tasks)\b", "coordinate"),
    "memory": (3, r"\b(?:project memory|zapamiet\w*|zapisz (fakt|decyzj\w*)|utrwal\w* fakt|record (a )?(fact|decision))\b", "memory"),
    "knowledge": (2, r"\b(?:knowledge base|knowledge index|baza wiedzy|indeks notatek|uporzadkuj notatki|organize notes)\b", "knowledge"),
    "report": (3, r"\b(?:daily report|weekly report|status report|raport\w*|reporting|podsumowanie tygodnia)\b", "report verify"),
    "dreaming": (4, r"\b(?:dreaming|retrospective|retrospektyw\w*|repeated friction|powtarzajac\w* (blad|problem)|lessons learned)\b", "dreaming"),
    "automation-plan": (3, r"\b(?:automat\w*|scheduled workflow|cron|recurring workflow|powtarzaln\w* proces)\b", "automation-plan"),
    "codex-cli": (4, r"\b(?:codex cli|run codex|uruchom codex|deleguj do codex)\b", "codex-cli verify"),
    "agent-cli": (4, r"\b(?:agent cli|claude code cli|opencode cli|delegate to (claude|opencode|agent)|deleguj do (claude|opencode|agenta))\b", "agent-cli verify"),
    "skill-scout": (4, r"\b(?:find (a )?skill\w*|discover skills|skill scout|znajdz skill\w*|poszukaj skill\w*)\b", "skill-scout"),
    "grill": (4, r"\b(?:grill|challenge (the )?plan|stress[- ]test (the )?plan|podwaz plan|przetestuj zalozenia|ryzykown\w* plan)\b", "grill"),
    "restructure": (4, r"\b(?:restructur\w*|reorganize (the )?folder|uporzadkuj (folder\w*|repozytorium|workspace)|porzadkowanie folder\w*)\b", "restructure verify"),
    "step-beyond": (4, r"\b(?:step beyond|one useful extra|jeden dodatkowy krok|dodatkowe male ulepszenie)\b", "step-beyond verify"),
    "plan": (1, r"\b(?:plan\w*|roadmap|harmonogram|zaplanuj\w*)\b", "plan"),
    "intake": (4, r"\b(?:intake|clarify (the )?brief|scope (the )?task|doprecyzuj brief|niejasn\w* brief|ustal wymagania)\b", "intake"),
}
SKILLS = frozenset("workspace-" + name for name in RULES) | {"workspace-router"}
CLIENT_ROUTES = {
    "ad-creative", "meta-ads", "social-content", "reels", "seo", "marketing",
    "design", "build", "humanizer",
}


def normalize(text):
    text = text.casefold().replace("ł", "l")
    return "".join(char for char in unicodedata.normalize("NFKD", text)
                   if not unicodedata.combining(char))


def route(brief, *, skill=None, client=False):
    """Return skill names and a short rationale; never echo or persist the brief."""
    if len(brief) > MAX_BRIEF:
        raise ValueError(f"brief exceeds {MAX_BRIEF} characters; summarize it first")
    if skill is not None and skill not in SKILLS:
        raise ValueError("unknown bundled skill")
    if skill:
        primary = skill.removeprefix("workspace-")
        candidates = [primary]
        status = "explicit"
    else:
        text = normalize(brief)
        scored = {name: weight for name, (weight, pattern, _) in RULES.items()
                  if re.search(pattern, text)}
        candidates = sorted(scored, key=lambda name: (-scored[name], name))
        leaders = {name for name in candidates if scored[name] == scored[candidates[0]]}
        if leaders == {"meta-ads", "ad-creative"}:
            primary, status = "meta-ads", "matched"
        elif not candidates:
            primary, status = None, "no_match"
        elif len(leaders) > 1:
            primary, status = None, "ambiguous"
        else:
            primary, status = candidates[0], "matched"
    steps = RULES[primary][2].split() if primary in RULES else ([primary] if primary else [])
    if client and primary in CLIENT_ROUTES:
        steps.insert(0, "company-brain")
    messages = {
        "explicit": "Explicit bundled skill selected; check scope and prerequisites.",
        "matched": "Task wording matched a bundled route; confirm intent before loading.",
        "ambiguous": "Multiple routes match equally; use the skill map or intake to decide.",
        "no_match": "No reliable keyword match; answer directly or choose a skill semantically.",
    }
    def prefix(name):
        return "workspace-" + name

    return {
        "status": status,
        "primary": prefix(primary) if primary else None,
        "next_skill": prefix(steps[0]) if steps else None,
        "route": [prefix(name) for name in steps],
        "candidates": [prefix(name) for name in candidates[:4]],
        "reason": messages[status],
        "advisory_only": True,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("brief", nargs="?", help="short non-sensitive task description")
    parser.add_argument("--stdin", action="store_true", help="read brief from UTF-8 standard input")
    parser.add_argument("--skill", choices=sorted(SKILLS), help="explicit bundled skill")
    parser.add_argument("--client", action="store_true", help="known real-business work")
    parser.add_argument("--json", action="store_true", help="machine-readable result")
    args = parser.parse_args()
    if args.stdin and args.brief is not None:
        parser.error("choose either a positional brief or --stdin")
    if not args.stdin and args.brief is None and not args.skill:
        parser.error("provide a brief, --stdin or --skill")
    if args.stdin:
        data = sys.stdin.buffer.read(MAX_BRIEF * 4 + 1)
        if len(data) > MAX_BRIEF * 4:
            parser.error("brief too large")
        try:
            brief = data.decode("utf-8-sig")
        except UnicodeDecodeError:
            parser.error("standard input must be UTF-8")
    else:
        brief = args.brief or ""
    try:
        result = route(brief, skill=args.skill, client=args.client)
    except ValueError as exc:
        parser.error(str(exc))
    if args.json:
        print(json.dumps(result, ensure_ascii=True, indent=2))
    else:
        print("Status:", result["status"])
        print("Next skill:", result["next_skill"] or "choose manually")
        print("Route:", " -> ".join(result["route"]) or "(none)")
        print("Candidates:", ", ".join(result["candidates"]) or "(none)")
        print(result["reason"])
        print("Advice only. Load one stage; no tools, installs or external actions are authorized.")


if __name__ == "__main__":
    main()
