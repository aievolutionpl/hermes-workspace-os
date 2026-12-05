# Skill router / Automatyczny dobór skilli

The workspace uses an explicit read-only routing step for meaningful tasks and changed bottlenecks. [AGENTS.md](AGENTS.md) instructs the agent to do this. It is not a background service, native event hook or model-powered classifier.

Run from the generated workspace (from the starter checkout use `starter/tools/route.py` instead):

```bash
python3 tools/route.py "Przygotuj Meta Ads dla klienta" --client
python3 tools/route.py "Napisz post na Facebooka" --json
python3 tools/route.py "Humanize this draft"
python3 tools/route.py --skill workspace-design
python3 tools/route.py --stdin --json
```

The last command reads UTF-8 until EOF. Prefer standard input rather than putting untrusted/private text in shell commands or history. Use a short non-sensitive summary, not a conversation, client record or artifact. The router does not echo, save or transmit the brief.

| Status | Meaning |
| --- | --- |
| matched | Check the recommended route against intent |
| ambiguous | Choose semantically from [SKILL_MAP](SKILL_MAP.md) or use intake |
| no_match | Answer directly or choose from the map |
| explicit | User-selected bundled skill; scope and prerequisites still apply |

JSON includes primary, next_skill, route, candidates, reason and advisory_only. For known real-business tasks add --client: applicable routes prepend Company Brain. Never assume the flag or approved claims from keywords alone.

| Request | Suggested sequence |
| --- | --- |
| Meta Ads for a known client | company-brain → meta-ads → ad-creative → visual-qa → verify → handoff |
| Organic social post | social-content → humanizer → verify → handoff |
| Improve a repository | improve → select the next skill after evidence and authorized scope |
| Compare campaign performance | campaign-measurement → verify → handoff |
| Diagnose a failing CI job | ci-triage → verify → handoff |
| Prioritize the backlog | backlog-triage → handoff |
| Humanize a draft | humanizer → verify |
| Review a graphic | visual-qa → verify |

Campaign measurement works from aggregate exports. Backlog triage works from existing task IDs. Both can run directly for client work because these steps need neither brand copy nor creative assets.

Open one stage's instructions and relevant references, not all skills at once. Recheck the blocker after producing the stage output. Skip irrelevant stages: for example, no visual QA for a text-only ad plan. For simple one-shot drafts, project bookkeeping may be unnecessary.

The CLI recommends bundled skills only. Explicit user-selected installed skills and project contracts may guide a better semantic choice. Use [SKILL_CATALOG](SKILL_CATALOG.md) and workspace-skill-scout to review pinned sources, license, dependencies and permissions before any optional install. The router cannot grant permissions, create accounts, publish, spend, install or modify files.

Polski: router działa lokalnie i dobiera ścieżkę na podstawie polskich i angielskich słów oraz fraz. Agent otwiera tylko jeden skill na etap. Gdy wynik jest niejednoznaczny, wybiera na podstawie intencji i mapy. Dla realnej firmy sprawdza Company Brain oraz zatwierdzone twierdzenia. Router sam nie uruchamia skilli ani narzędzi.
