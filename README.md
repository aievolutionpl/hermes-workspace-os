<p align="center">
  <img src="assets/readme/hero-en.svg" alt="Agent Workspace: new chat, same project" width="100%">
</p>

<h1 align="center">Agent Workspace</h1>

<p align="center">
  <b>Your agent forgets. This folder does not.</b><br>
  A portable workspace with durable project memory, 33 skills and verified handoffs.<br>
  New chat. Same project. Works with the agent you already use.
</p>

<p align="center">
  <img alt="33 skills" src="https://img.shields.io/badge/skills-33-c6f432?style=flat-square&labelColor=0f3b46">
  <img alt="Hermes, Codex, Claude Code, Cursor or plain chat" src="https://img.shields.io/badge/agents-Hermes%20·%20Codex%20·%20Claude%20Code%20·%20Cursor%20·%20chat-c6f432?style=flat-square&labelColor=0f3b46">
  <img alt="Zero dependencies" src="https://img.shields.io/badge/dependencies-zero-c6f432?style=flat-square&labelColor=0f3b46">
  <img alt="MIT license" src="https://img.shields.io/badge/license-MIT-c6f432?style=flat-square&labelColor=0f3b46">
  <a href="https://github.com/aievolutionpl/agent-workspace/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/aievolutionpl/agent-workspace/actions/workflows/ci.yml/badge.svg"></a>
</p>

<p align="center">
  <a href="README.pl.md">Po polsku</a> ·
  <a href="#quick-start">Quick start</a> ·
  <a href="#what-should-the-agent-read">Read order</a> ·
  <a href="#automatic-skill-routing">Auto router</a> ·
  <a href="#33-skills">Skills</a> ·
  <a href="#company-brain">Company brain</a> ·
  <a href="#upgrading">Upgrading</a> ·
  <a href="SECURITY.md">Security</a>
</p>

---

## Why Agent Workspace?

AI agents are useful at individual tasks, but ongoing projects need something more than a good prompt. When the conversation resets, decisions, unfinished work and verification details can be lost. Switching tools can mean explaining the same project again.

**Agent Workspace turns the project folder into a durable working context.** It is a lightweight starter, not a new AI model, hosted service or agent runtime. You use the AI tools you already have.

| Without a shared workspace | With Agent Workspace |
| --- | --- |
| Repeat the brief in each chat | Start from the current context and the named task |
| Decisions disappear into conversation history | Keep approved decisions and sourced facts in dedicated files |
| Ask the agent to invent a process each time | Select a relevant, reusable skill for the next step |
| “Done” is just a message | Record the actual check and its result |
| Switching agents means starting over | Hand off the result, status and next action in the same folder |

These are intended workflow benefits, not measured speed or token-saving guarantees. They depend on the agent following the instructions and having access to the project files.

<p align="center">
  <img src="assets/readme/architecture-en.svg" alt="Architecture: compatible agents read AGENTS.md and access context, memory, skills, output and evidence in a shared folder" width="100%">
</p>

The project grew out of our work with [Hermes](https://hermes-agent.nousresearch.com/) and is designed to be portable across file-capable assistants. **One rule holds it together: every piece of information has exactly one home.**

### Who is it for?

- **Developers:** keep a bug fix, design decision, test result and handoff together across coding sessions.
- **Creative teams and agencies:** reuse brand references, approved claims and content procedures across campaigns.
- **Researchers and operators:** preserve source-backed facts, task ownership, checks and repeatable workflows.
- **Anyone using several AI tools:** choose the best tool for each step without making the chat transcript your project database.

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
| **Gemini CLI** | Create or upgrade with `--gemini`. `GEMINI.md` points to `AGENTS.md`; follow the read order and open the relevant skill. |
| **Chat only** | `python3 workspace.py bootstrap --skill workspace-reels`, paste the packet with your brief. You save the files. |

### Your first prompt

Open the generated workspace in your agent, then try:

> Read START_HERE.md, ACTIVE_CONTEXT.md and TASKS.md. Identify the current task or create one from my brief. Use the router in ROUTER.md or choose one skill from SKILL_MAP.md. Work in the project folder, verify the result and save the next action before stopping. Ask before publishing or making external changes.

In chat-only mode you paste the bootstrap packet and save the returned files yourself. See the [connection guide](starter/BOOTSTRAP.md) for all modes.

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
  → ROUTER.md / SKILL_MAP.md  pick ONE skill for the current bottleneck

Finishing?
  → update TASKS.md once → promote stable facts → leave one next action
```

## The work loop

<p align="center">
  <img src="assets/readme/work-loop-en.svg" alt="Work loop: intake and plan, build, verify, handoff, then review and propose improvements for human approval" width="100%">
</p>

The workflow is simple: define a testable outcome, select the appropriate procedure, execute it, save evidence and leave a clear next action. If a check fails or a requirement is missing, record the failure or blocker rather than claiming success.

### Example: one website, two sessions

Imagine a small business asks you to improve its landing page. This is an illustrative scenario, not an actual project run.

| Session | Work | What survives |
| --- | --- | --- |
| Day 1 · Codex | Define the task, load the design and build skills in sequence, implement a small change | Task ID, agreed direction, changed files |
| Before stopping | Run the appropriate checks, record the verdict and write the handoff | Evidence and the exact next action |
| Day 2 · Claude Code | Open the same accessible workspace and read the named task | Continue the outstanding work without reconstructing the previous conversation |
| Review | Inspect the results and any repeated verification problems | A proposed improvement, only applied after human approval |

The agents are examples; their roles are not hard-coded. Sharing a folder is not automatic synchronization or concurrent task orchestration. Use one writer per shared record, and [workspace-coordinate](starter/.agents/skills/workspace-coordinate/SKILL.md) when multiple contributors are involved.

### Learning without silent changes

Daily and weekly reports read a local activity journal. **Dreaming** looks for a recurring pattern backed by evidence across tasks and proposes one small, reversible improvement, or no change if evidence is insufficient. It never rewrites memory or skills by itself. See [GUIDE](starter/GUIDE.md) for commands, fictional demo data and human review.

## Automatic skill routing

No need to remember 33 skill names. For meaningful work the agent uses a local router to recommend the next skill and a short sequence.

```bash
# In the generated workspace:
python3 tools/route.py "Prepare Meta Ads for a client" --client
python3 tools/route.py "Write a social media post" --json
```

| Request | Suggested sequence |
| --- | --- |
| Meta ads for a known business | Company Brain → Meta Ads → Ad Creative → Visual QA → Verify → Handoff |
| Write a social post | Social Content → Humanizer → Verify → Handoff |
| Improve a project | Improve → choose next skill from the audit |
| Review a graphic | Visual QA → Verify |

The router runs locally without a model, API or brief persistence. English and Polish keyword/phrase rules are advisory; ambiguous requests are resolved by the agent using intent and the skill map. It never installs or executes skills automatically. Load **one skill for the current stage**, not the whole library. See [ROUTER.md](starter/ROUTER.md).

## 33 skills

<p align="center">
  <img src="assets/readme/skills-en.svg" alt="33 reusable skills grouped into creation, growth, project operations and agent learning" width="100%">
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
| `workspace-humanizer` | `workspace-ad-creative` | `workspace-improve` | `workspace-router` |
| `workspace-visual-qa` | `workspace-social-content` |  |  |

**New skills:** Humanizer improves writing without changing facts; Improve audits and prioritizes changes; Ad Creative plans visual ads; Social Content creates posts; Visual QA inspects actual renders; Router recommends the next skill.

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
  <img src="assets/readme/memory-en.svg" alt="Project memory: context, tasks, facts, decisions, verification evidence and project contracts" width="100%">
</p>

| Home | Keeps | Never keeps |
| --- | --- | --- |
| `ACTIVE_CONTEXT.md` | Current outcome, blocker, next action | The whole task board |
| `TASKS.md` | ID, owner, status, evidence link | Guesses marked as done |
| `memory/FACTS.md` | Verified statements with a source | Temporary observations |
| `memory/DECISIONS.md` | Who decided, why, when to revisit | Conclusions without authority |
| `projects/<id>/CONTEXT.md` | Exact project inputs, process and check | Facts or drafts copied from other files |
| `output/<task-id>/` | The deliverable for a particular run | Stable reference material |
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

## What it is (and is not)

Agent Workspace is a local, human-readable project structure plus Python utilities and a library of reusable skill instructions. Setup does not require an AI API key or third-party Python packages; your chosen AI assistant may still need its own subscription, model access and tools.

It does **not** make every assistant remember automatically, enforce permissions as a sandbox, provide a model, synchronize devices or start a background agent. Continuity comes from maintaining the workspace files. Use appropriate access controls, review skills before trusting them and keep sensitive client data out of shared workspaces.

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
