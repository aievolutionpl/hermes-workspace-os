<p align="center">
  <img src="assets/workspace-banner.webp" alt="Agent Workspace: new chat, same project" width="100%">
</p>

<h1 align="center">Agent Workspace</h1>

<p align="center">
  <b>New chat. Same project.</b><br>
  A folder your AI agent can pick up tomorrow, with the brief, the last decision and the next step.
</p>

<p align="center">
  <img alt="27 skills" src="https://img.shields.io/badge/skills-27-c6f432?style=flat-square&labelColor=0f3b46">
  <img alt="Hermes, Codex, Claude Code, Cursor or plain chat" src="https://img.shields.io/badge/agents-Hermes%20·%20Codex%20·%20Claude%20Code%20·%20Cursor%20·%20chat-c6f432?style=flat-square&labelColor=0f3b46">
  <img alt="Zero dependencies" src="https://img.shields.io/badge/dependencies-zero-c6f432?style=flat-square&labelColor=0f3b46">
  <img alt="MIT license" src="https://img.shields.io/badge/license-MIT-c6f432?style=flat-square&labelColor=0f3b46">
  <a href="https://github.com/aievolutionpl/agent-workspace/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/aievolutionpl/agent-workspace/actions/workflows/ci.yml/badge.svg"></a>
</p>

<p align="center">
  <a href="README.pl.md">Po polsku</a> ·
  <a href="#quick-start">Quick start</a> ·
  <a href="#what-should-the-agent-read">Read order</a> ·
  <a href="#27-skills">Skills</a> ·
  <a href="#company-brain">Company brain</a> ·
  <a href="#upgrading">Upgrading</a> ·
  <a href="SECURITY.md">Security</a>
</p>

---

## Why

Every new chat forgets. You re-explain the brief, the agent asks again what was decided, and yesterday's evidence is buried in a scrollback nobody reads.

Agent Workspace is the structure we run every day with [Hermes](https://hermes-agent.nousresearch.com/), turned into a public starter. **One rule holds it together: every piece of information has exactly one home.** A new agent reads a short entry point, opens the linked task and carries on.

<p align="center">
  <img src="assets/workspace-anatomy.webp" alt="Anatomy of an agent workspace: memory, skills, projects, evidence, reports and playbooks around one agent" width="88%">
</p>

## Quick start

```bash
git clone https://github.com/aievolutionpl/agent-workspace.git
cd agent-workspace
python3 workspace.py init ../my-agent-workspace --dry-run   # preview, no writes
python3 workspace.py init ../my-agent-workspace             # add --claude for Claude Code
python3 workspace.py doctor ../my-agent-workspace
```

**Needs:** Python 3.10+. Git for cloning and native skill discovery. No API keys, no packages, no network calls during setup.

| Option | Does |
| --- | --- |
| `--claude` | Also copies the skills into `.claude/skills/`, where Claude Code looks for them |
| `--gemini` | Adds `GEMINI.md`, a one-line pointer to `AGENTS.md` for Gemini CLI |
| `--track-memory` | Lets Git track the task board, context, memory and evidence. Use it only for a private repository |
| `--no-git` | Plain folder without `git init` |

## Connect your agent

Every workspace ships an `AGENTS.md` with the read order and rules, and its skills live in `.agents/skills/`, the cross-tool [Agent Skills](https://agentskills.io/specification) location.

| Your agent | How it connects |
| --- | --- |
| **Hermes** | Reads `AGENTS.md` and `.agents/skills/`. Review the skills, then run `hermes skills trust` inside the workspace (`hermes skills untrust` reverts it). |
| **Codex, Cursor, OpenCode, Copilot** | Open the folder. `AGENTS.md` and `.agents/skills/` are picked up natively. |
| **Claude Code** | Create the workspace with `--claude` (or run `upgrade --claude` later). `CLAUDE.md` imports `AGENTS.md`. |
| **Chat only** | `python3 workspace.py bootstrap --skill workspace-reels`, paste the packet with your brief. You save the files. |

## What should the agent read?

Borrowed from our own vault: **don't read everything; answer the question, open only what it needs.** The same tree ships in every workspace's `AGENTS.md` and `START_HERE.md`.

```text
New session?
  → ACTIVE_CONTEXT.md        what is happening now + the one next action
  → TASKS.md                 status, owner, evidence link

Need a confirmed fact?
  → memory/FACTS.md          source, date, scope (client facts: its company brain)

Why was this decided?
  → memory/DECISIONS.md      who, why, alternatives, when to revisit

Is it really done?
  → evidence/<task-id>/      the actual check, not a summary of it

Starting real work?
  → SKILL_MAP.md             pick ONE skill for the current bottleneck

Finishing?
  → update TASKS.md once → promote stable facts → leave one next action
```

## The work loop

```mermaid
flowchart LR
  A[Brief] --> B[Build]
  B --> C[Verify]
  C --> D[Handoff]
  D --> E[Review]
  E -. Dreaming proposes .-> F[Better skill]
  F -. you approve .-> B
```

<p align="center">
  <img src="assets/first-task-flow.webp" alt="From brief to better work: brief, build, verify, handoff, review" width="70%">
</p>

Daily and weekly reports read a local journal. **Dreaming** spots lessons repeated across different tasks and proposes one change. It never rewrites memory or skills by itself. Commands and demo data: [GUIDE](starter/GUIDE.md).

## 27 skills

<p align="center">
  <img src="assets/skills-stack.webp" alt="Skills, stacked: built-in skills at the core, linked upstream skills around them" width="80%">
</p>

Load **one** for the current bottleneck. Full table with outputs: [SKILL_MAP](starter/SKILL_MAP.md). Every skill passes the Agent Skills spec check (`python3 workspace.py check-skills`) and its description says when to use it, so agents pick the right one.

| Create | Grow | Run the project | Agents and learning |
| --- | --- | --- | --- |
| `workspace-design` | `workspace-company-brain` | `workspace-intake` | `workspace-codex-cli` |
| `workspace-build` | `workspace-marketing` | `workspace-plan` | `workspace-agent-cli` |
| `workspace-docs` | `workspace-reels` | `workspace-research` | `workspace-continuity` |
| `workspace-step-beyond` | `workspace-meta-ads` | `workspace-verify` | `workspace-coordinate` |
| `workspace-knowledge` | `workspace-seo` | `workspace-git-review` | `workspace-memory` |
| `workspace-restructure` | `workspace-grill` | `workspace-handoff` | `workspace-report` |
|  |  | `workspace-automation-plan` | `workspace-dreaming` |
|  |  |  | `workspace-skill-scout` |

**Ready-made routes:** company-brain → marketing → reels → verify (client content) · company-brain → meta-ads → evidence (ad test) · design → build → verify (website) · seo → build → verify (search fix).

Every skill is original, MIT-licensed and comes with a worked fictional example. Need more? The [pinned catalog](starter/SKILL_CATALOG.md) links upstream skills at exact commits: Remotion, Hyperframes, Impeccable, Superpowers, marketing and SEO packs, Company Brain Builder, plus our own toolbox. `workspace-skill-scout` vets one before you use it. Nothing installs automatically.

## Company brain

Agents write generic or invented copy when they don't know the business. `workspace-company-brain` gives each client one source-backed folder under `projects/<client>/brain/`, built with [Company Brain Builder](https://github.com/aievolutionpl/company-brain): website capture, research, owner confirmation, then an agent pack.

- `AGENT_CONTEXT.md` is the briefing every downstream skill reads first.
- `approved_claims.json` is the only source of claims allowed in public copy. Marketing, reels, Meta ads, SEO, design and build skills all check it.
- `brand_tokens.css` / `.json` give design and build real colours and fonts.
- `memory/FACTS.md` keeps one pointer line per client, never a second copy of the facts.

The CLI is optional and installed by you. Without it the skill runs in manual mode with the same file contract. Client folders stay Git-ignored.

## Folders that tell the agent what to load

Borrowed from [Interpretable Context Methodology](https://arxiv.org/abs/2603.16021) and its [icm-architect](https://github.com/RinDig/icm-architect) skill: let the folder structure do the orchestration.

- **Project contracts.** A repeating project gets `projects/<id>/CONTEXT.md`: exact inputs (this run vs every run), a *Do NOT load* line, the process, outputs and the check. The agent loads that and nothing else.
- **Factory vs product.** Stable material (voice, rules, brand) lives in `projects/<id>/reference/`; each run's work lands in `output/<task-id>/`.
- **Status on disk.** Line 1 of `evidence/<task-id>/verify.md` is the verdict: `pass`, `fail: <why>` or `blocked: <why>`. A fail stops the work there.
- **Walk test.** `python3 tools/check.py` checks every relative link and contract input, flags routing files that grew too big and lists task verdicts. `doctor` runs it too.
- **Generated indexes.** `python3 tools/index.py <folder>` writes `_index.md` from the notes' own titles, descriptions and status.
- **Restructure.** `workspace-restructure` turns a messy folder into this layout: inventory, classify, find referrers, approved move map, copy-verify-remove.

## Memory that survives a new chat

<p align="center">
  <img src="assets/workspace-map.webp" alt="What your agent keeps: context, tasks, facts, decisions, evidence" width="70%">
</p>

| Home | Keeps | Never keeps |
| --- | --- | --- |
| `ACTIVE_CONTEXT.md` | Current outcome, blocker, next action | The whole task board |
| `TASKS.md` | ID, owner, status, evidence link | Guesses marked as done |
| `memory/FACTS.md` | Verified statements with a source | Temporary observations |
| `memory/DECISIONS.md` | Who decided, why, when to revisit | Conclusions without authority |
| `projects/<client>/brain/` | Client facts with status and sources | Unconfirmed claims marked as public |
| `evidence/<task-id>/` | The real check and its result | Secrets or account exports |
| `learning/` | Proposals waiting for your review | Auto-applied changes |

Playbook: [PROJECT_MEMORY](starter/PROJECT_MEMORY.md). Project memory stays separate from your agent's profile memory.

## Upgrading

```bash
cd agent-workspace && git pull
python3 workspace.py upgrade ../my-agent-workspace --dry-run
python3 workspace.py upgrade ../my-agent-workspace
```

Each workspace records a manifest with file hashes in `.workspace/manifest.json`. `upgrade` adds new files and updates the ones you never touched. Files you changed stay as they are; the new version lands in `.workspace/incoming/` for a manual merge. Your board, context and memory are never overwritten. Workspaces from 1.x (skills in `.hermes/skills/`) upgrade too: the old copies are left in place and `doctor` reminds you to remove them.

`doctor` checks structure, validates every skill against the spec, checks the activity journal and scans for common key formats (private keys, GitHub, OpenAI, Anthropic, AWS, Slack, Google). It reports the file, never the value.

## Try it in two minutes

Start your agent in the new workspace and paste the prompt from [the fictional garden brief](starter/examples/community-garden/brief.md). A good run saves `output/garden-handoff.md`, updates `TASKS.md` and **leaves the unfilled watering slot open** instead of inventing a volunteer. Compare with [the reference handoff](starter/examples/community-garden/expected-handoff.md).

## What it never does

No profile copies, credentials, installed dependencies or upstream skills. No scheduled jobs, gateways, publishing, ad spend or account access. Working notes and outputs are Git-ignored by default; that prevents accidents, it is not access control. More in [SECURITY](SECURITY.md).

## Contribute

```bash
python3 -m unittest discover -s tests -v
python3 workspace.py check-skills
```

CI runs both on Linux, macOS and Windows with Python 3.10 and 3.13, and checks the pinned catalog links every week. See the [contribution guide](CONTRIBUTING.md), [changelog](CHANGELOG.md) and [roadmap](docs/audit-and-roadmap.md).

---

<p align="center">
  <b>Your agent shouldn't start from zero every morning.</b><br>
  If this saved you one re-explanation, star the repo and send it to someone building with agents.<br><br>
  <sub>Built in the open by <a href="https://www.aievolutionpolska.pl/">AI Evolution Polska</a> · <a href="LICENSE">MIT</a> · Independent community project, not affiliated with Nous Research</sub>
</p>
