# Upstream skill catalog / Katalog zewnętrznych skilli

Links only: nothing here is bundled, installed, run, or implied to be interoperable with your Hermes setup. Browse a pinned `SKILL.md` and its companion files before granting it access. License notes describe the linked source, not a grant from Workspace OS.

To katalog linków: starter niczego stąd nie instaluje ani nie uruchamia. Zacznij od mapy skilli w workspace. Z tej listy wybierz **jedno** brakujące narzędzie, przejrzyj pliki pomocnicze i uprawnienia, a pierwszą próbę wykonaj na fikcyjnych danych.

**Good first picks / Od czego zacząć:** Verification before completion for general work; Doc co-authoring for writing; Concept diagrams for explaining a process.


## Choose one workflow / Wybierz jeden workflow

- **Vertical video / Rolki:** start with `workspace-reels`; pick Remotion for React-based timelines, or Hyperframes for HTML-first motion, only when you can render and review locally.
- **Meta Ads:** start with `workspace-meta-ads` for the test plan; use Meta Ads Designer for the visual draft or `ad-creative` for additional creative hypotheses. Keep account changes and publication separate.
- **SEO:** start with `workspace-seo`; use `seo-audit` for technical depth or `ai-seo` to plan visibility checks for AI search.
- **Web and product / Strony i produkty:** use `workspace-design` before `workspace-build`; add Impeccable for interface critique, or Superpowers for implementation discipline.

To try an upstream skill manually, open its exact pinned file, review its license and companion references, and ask your agent to read it explicitly. If you want a local copy and the license permits it, review the whole skill folder at the same commit and keep the attribution. Start in a disposable workspace before granting additional tools or permissions. A public link is not an endorsement of every command or permission in the target.

## [obra/superpowers](https://github.com/obra/superpowers)

[Repository MIT license](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/LICENSE)

- **[Brainstorming](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/brainstorming/SKILL.md)** — Compare design options before building / Porównaj warianty projektu. MIT (repository); may require design approval and a written spec.
- **[Systematic debugging](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/systematic-debugging/SKILL.md)** — Find the cause of a bug / Znajdź przyczynę błędu. MIT (repository); can ask for diagnostics and a regression test.
- **[Test-driven development](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/test-driven-development/SKILL.md)** — Write a failing test first / Zacznij od testu, który wykrywa brak. MIT (repository); expects a working test runner and may prescribe rewriting premature code.
- **[Verification before completion](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/verification-before-completion/SKILL.md)** — Verify before claiming success / Sprawdź, zanim ogłosisz wynik. MIT (repository); runs project checks that you should inspect first.

## [anthropics/skills](https://github.com/anthropics/skills)

- **[Doc co-authoring](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/doc-coauthoring/SKILL.md)** — Draft and reader-test documents / Napisz dokument i sprawdź go z perspektywy czytelnika. Read-only recommendation; no directory license verified. Reader testing assumes a separate Claude session.
- **[Frontend design](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/frontend-design/SKILL.md)** — Turn a UI brief into a visual direction / Zbuduj kierunek wizualny z briefu. [Apache-2.0](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/frontend-design/LICENSE.txt); may modify frontend code.
- **[PDF](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/pdf/SKILL.md)** — Extract or assemble PDF files / Odczytaj lub złóż PDF. [Apache-2.0](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/pdf/LICENSE.txt); may use pypdf and write files.
- **[Webapp testing](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/webapp-testing/SKILL.md)** — Test a local UI / Przetestuj lokalny interfejs. [Apache-2.0](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/webapp-testing/LICENSE.txt); needs Playwright and a browser, and can start a local server.

## [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills)

- **[React best practices](https://github.com/vercel-labs/agent-skills/blob/5a37a6329fbad3666c3207392a6a7c0110e92efb/skills/react-best-practices/SKILL.md)** — Review React and Next.js performance / Przejrzyj wydajność React i Next.js. MIT declared in SKILL.md; measure changes in a relevant project.
- **[Web design guidelines](https://github.com/vercel-labs/agent-skills/blob/5a37a6329fbad3666c3207392a6a7c0110e92efb/skills/web-design-guidelines/SKILL.md)** — Review interface code / Przejrzyj kod interfejsu. Read-only recommendation; no directory license verified. Consult the companion command reference.

## [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent)

[Repository MIT license](https://github.com/NousResearch/hermes-agent/blob/b49622d03f1b4e6e8bfa5e5ed1e6490d99ef25cb/LICENSE)

- **[Concept diagrams](https://github.com/NousResearch/hermes-agent/blob/b49622d03f1b4e6e8bfa5e5ed1e6490d99ef25cb/optional-skills/creative/concept-diagrams/SKILL.md)** — Explain a concept visually / Wyjaśnij pojęcie diagramem. MIT; uses a companion template and writes HTML.
- **[Simple English](https://github.com/NousResearch/hermes-agent/blob/b49622d03f1b4e6e8bfa5e5ed1e6490d99ef25cb/optional-skills/creative/simple-english/SKILL.md)** — Simplify English instructions / Uprość angielskie instrukcje. MIT; audit uses a checklist; rewrite mode can edit files.

## [aievolutionpl/meta-ads-designer](https://github.com/aievolutionpl/meta-ads-designer)

- **[Meta Ads Designer](https://github.com/aievolutionpl/meta-ads-designer/blob/1710a3b2c34f70630371c6525fbe811a8f938edf/SKILL.md)** — Visual ad production; review model/API needs and any companion tooling. Repository license: mit.

## [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills)

- **[product-marketing](https://github.com/coreyhaines31/marketingskills/blob/68882ca594fc09dccb6385118df4b06ded66a26e/skills/product-marketing/SKILL.md)** — Positioning and product context; may write a project context note. Repository license: mit.
- **[content-strategy](https://github.com/coreyhaines31/marketingskills/blob/68882ca594fc09dccb6385118df4b06ded66a26e/skills/content-strategy/SKILL.md)** — Editorial pillars; requires a real audience brief. Repository license: mit.
- **[social](https://github.com/coreyhaines31/marketingskills/blob/68882ca594fc09dccb6385118df4b06ded66a26e/skills/social/SKILL.md)** — Organic distribution and repurposing; keep posting disabled. Repository license: mit.
- **[ads](https://github.com/coreyhaines31/marketingskills/blob/68882ca594fc09dccb6385118df4b06ded66a26e/skills/ads/SKILL.md)** — Campaign planning across channels; platform access is separate. Repository license: mit.
- **[ad-creative](https://github.com/coreyhaines31/marketingskills/blob/68882ca594fc09dccb6385118df4b06ded66a26e/skills/ad-creative/SKILL.md)** — Creative experiments; use verified claims and performance data. Repository license: mit.
- **[seo-audit](https://github.com/coreyhaines31/marketingskills/blob/68882ca594fc09dccb6385118df4b06ded66a26e/skills/seo-audit/SKILL.md)** — Technical and on-page triage; browser and Search Console strengthen evidence. Repository license: mit.
- **[ai-seo](https://github.com/coreyhaines31/marketingskills/blob/68882ca594fc09dccb6385118df4b06ded66a26e/skills/ai-seo/SKILL.md)** — AI search visibility; observations are not ranking guarantees. Repository license: mit.
- **[video](https://github.com/coreyhaines31/marketingskills/blob/68882ca594fc09dccb6385118df4b06ded66a26e/skills/video/SKILL.md)** — Choose an editing or rendering route; models and APIs may incur cost. Repository license: mit.

## [remotion-dev/skills](https://github.com/remotion-dev/skills)

- **[remotion-best-practices](https://github.com/remotion-dev/skills/blob/10b5cd071dbddba63e0cf14f651a0dea529eae53/skills/remotion-best-practices/SKILL.md)** — Programmatic React video; dependencies and product licensing are separate. Repository license: not confirmed in metadata; browse only.
- **[remotion-captions](https://github.com/remotion-dev/skills/blob/10b5cd071dbddba63e0cf14f651a0dea529eae53/skills/remotion-captions/SKILL.md)** — Captions for short-form; use consented media and proofread the transcript. Repository license: not confirmed in metadata; browse only.

## [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)

- **[Hyperframes](https://github.com/heygen-com/hyperframes/blob/ca034071d0a63afdf41d75d390188250bc87289e/skills/hyperframes/SKILL.md)** — HTML-first motion production; requires a separate renderer and dependencies. Repository license: apache-2.0.

## [pbakaus/impeccable](https://github.com/pbakaus/impeccable)

- **[Impeccable](https://github.com/pbakaus/impeccable/blob/160d91b474822861cdc0613f3d5d65738c2d97ac/.agents/skills/impeccable/SKILL.md)** — Frontend design and review; may modify project code and needs companion files. Repository license: apache-2.0.

## Agent CLI references / Narzędzia terminalowe

These links are to tools, not skill bundles. The starter includes local playbooks `workspace-codex-cli` and `workspace-agent-cli` alongside these references.

- [OpenAI Codex](https://github.com/openai/codex) — code review, implementation and CLI docs.
- [Claude Code](https://github.com/anthropics/claude-code) — terminal-based coding workflow.
- [OpenCode](https://github.com/anomalyco/opencode) — terminal agent with configurable model providers.
