<p align="center">
  <img src="assets/workspace-banner.png" alt="Agent Workspace — New chat. Same project." width="100%">
</p>

<h1 align="center">Agent Workspace</h1>

<p align="center">
  <b>New chat. Same project.</b><br>
  A folder your AI agent can pick up tomorrow — brief, last decision and next step included.
</p>

<p align="center">
  <img alt="25 skills" src="https://img.shields.io/badge/skills-25-c6f432?style=flat-square&labelColor=0f3b46">
  <img alt="Hermes, Codex, Claude Code or plain chat" src="https://img.shields.io/badge/agents-Hermes%20·%20Codex%20·%20Claude%20Code%20·%20chat-c6f432?style=flat-square&labelColor=0f3b46">
  <img alt="Zero dependencies" src="https://img.shields.io/badge/dependencies-zero-c6f432?style=flat-square&labelColor=0f3b46">
  <img alt="MIT license" src="https://img.shields.io/badge/license-MIT-c6f432?style=flat-square&labelColor=0f3b46">
</p>

<p align="center">
  <a href="README.pl.md">🇵🇱 Po polsku</a> ·
  <a href="#-quick-start">⚡ Quick start</a> ·
  <a href="#-what-should-the-agent-read">🧭 Read order</a> ·
  <a href="#-25-skills">🧰 Skills</a> ·
  <a href="SECURITY.md">🔒 Security</a>
</p>

---

## 🤔 Why

Every new chat forgets. You re-explain the brief, the agent asks again what was decided, and yesterday’s evidence is buried in a scrollback nobody reads.

Agent Workspace is the structure we run every day with [Hermes](https://hermes-agent.nousresearch.com/), turned into a public starter. **One rule holds it together: every piece of information has exactly one home.** A new agent reads a short entry point, opens the linked task and carries on.

<p align="center">
  <img src="assets/workspace-anatomy.png" alt="Anatomy of an agent workspace: memory, skills, projects, evidence, reports and playbooks around one agent" width="88%">
</p>

## ⚡ Quick start

```bash
git clone https://github.com/aievolutionpl/agent-workspace.git
cd agent-workspace
python3 workspace.py init ../my-agent-workspace     # add --no-git for a plain folder
python3 workspace.py doctor ../my-agent-workspace
```

**Needs:** Python 3.10+. Git only for cloning and native Hermes discovery. No API keys, no packages, no network calls during setup.

Open `START_HERE.md` in the new folder, then connect your agent:

| Your agent | How it connects |
| --- | --- |
| 🪽 **Hermes** | Review `.hermes/skills/`, then run `hermes skills trust` inside the workspace (`hermes skills untrust` reverts it). |
| 🛠️ **Codex · Claude Code · Cursor · OpenCode** | Open the folder and paste the prompt from [BOOTSTRAP](starter/BOOTSTRAP.md). |
| 💬 **Chat only** | `python3 workspace.py bootstrap --skill workspace-reels` → paste the packet with your brief. You save the files. |

## 🧭 What should the agent read?

Borrowed from our own vault: **don’t read everything — answer the question, open only what it needs.** The same tree ships in every workspace’s `START_HERE.md`.

```text
New session?
  → ACTIVE_CONTEXT.md        what is happening now + the one next action
  → TASKS.md                 status, owner, evidence link

Need a confirmed fact?
  → memory/FACTS.md          source, date, scope

Why was this decided?
  → memory/DECISIONS.md      who, why, alternatives, when to revisit

Is it really done?
  → evidence/<task-id>/      the actual check, not a summary of it

Starting real work?
  → SKILL_MAP.md             pick ONE skill for the current bottleneck

Finishing?
  → update TASKS.md once → promote stable facts → leave one next action
```

## 🔁 The work loop

```mermaid
flowchart LR
  A[📥 Brief] --> B[🔨 Build]
  B --> C[✅ Verify]
  C --> D[🤝 Handoff]
  D --> E[📊 Review]
  E -. Dreaming proposes .-> F[💡 Better skill]
  F -. you approve .-> B
```

<p align="center">
  <img src="assets/first-task-flow.png" alt="From brief to better work: brief, build, verify, handoff, review" width="70%">
</p>

Daily and weekly reports read a local journal. **Dreaming** spots lessons repeated across different tasks and proposes one change — it never rewrites memory or skills by itself. Commands and demo data: [GUIDE](starter/GUIDE.md).

## 🧰 25 skills

<p align="center">
  <img src="assets/skills-stack.png" alt="Skills, stacked: 25 built-in skills at the core, 50 linked upstream skills around them" width="80%">
</p>

Load **one** for the current bottleneck. Full table with outputs: [SKILL_MAP](starter/SKILL_MAP.md).

| 🎨 Create | 📣 Grow | 🧱 Run the project | 🤖 Agents & learning |
| --- | --- | --- | --- |
| `workspace-design` | `workspace-marketing` | `workspace-intake` | `workspace-codex-cli` |
| `workspace-build` | `workspace-reels` | `workspace-plan` | `workspace-agent-cli` |
| `workspace-docs` | `workspace-meta-ads` | `workspace-research` | `workspace-continuity` |
| `workspace-step-beyond` | `workspace-seo` | `workspace-verify` | `workspace-coordinate` |
| `workspace-knowledge` | `workspace-grill` | `workspace-git-review` | `workspace-memory` |
|  |  | `workspace-handoff` | `workspace-report` |
|  |  | `workspace-automation-plan` | `workspace-dreaming` |
|  |  |  | `workspace-skill-scout` |

**Ready-made routes:** design → build → verify (website) · marketing → reels → verify (organic video) · marketing → meta-ads → evidence (ad test) · seo → build → verify (search fix).

Every skill is original, MIT-licensed and comes with a worked fictional example. Need more? The [pinned catalog](starter/SKILL_CATALOG.md) links **50 upstream skills** at exact commits — Remotion, Hyperframes, Impeccable, Superpowers, marketing and SEO packs, plus our own toolbox: Obsidian notes, Matt Pocock’s engineering set, Archify, browser control, Last 30 days and more. `workspace-skill-scout` vets one before you use it. Nothing installs automatically.

## 🧠 Memory that survives a new chat

<p align="center">
  <img src="assets/workspace-map.png" alt="What your agent keeps: context, tasks, facts, decisions, evidence" width="70%">
</p>

| Home | Keeps | Never keeps |
| --- | --- | --- |
| `ACTIVE_CONTEXT.md` | Current outcome, blocker, next action | The whole task board |
| `TASKS.md` | ID, owner, status, evidence link | Guesses marked as done |
| `memory/FACTS.md` | Verified statements with a source | Temporary observations |
| `memory/DECISIONS.md` | Who decided, why, when to revisit | Conclusions without authority |
| `evidence/<task-id>/` | The real check and its result | Secrets or account exports |
| `learning/` | Proposals waiting for your review | Auto-applied changes |

Playbook: [PROJECT_MEMORY](starter/PROJECT_MEMORY.md). Project memory stays separate from your agent’s profile memory.

## 🎯 Try it in two minutes

Start your agent in the new workspace and paste the prompt from [the fictional garden brief](starter/examples/community-garden/brief.md). A good run saves `output/garden-handoff.md`, updates `TASKS.md` and **leaves the unfilled watering slot open** instead of inventing a volunteer. Compare with [the reference handoff](starter/examples/community-garden/expected-handoff.md).

## 🔒 What it never does

No profile copies, credentials, installed dependencies or upstream skills. No scheduled jobs, gateways, publishing, ad spend or account access. Working notes and outputs are Git-ignored by default — accident prevention, not access control. Want auto-loaded project rules? Write your own `AGENTS.md` ([Hermes context files](https://hermes-agent.nousresearch.com/docs/user-guide/features/context-files)). More in [SECURITY](SECURITY.md).

## 🧪 Contribute

```bash
python3 workspace.py init ../preview --dry-run
python3 -m unittest discover -s tests -v
```

`init` refuses existing folders; `doctor` checks structure, not your model. See the [contribution guide](CONTRIBUTING.md) and [roadmap](docs/audit-and-roadmap.md).

---

<p align="center">
  <b>Your agent shouldn’t start from zero every morning.</b><br>
  If this saved you one re-explanation, ⭐ the repo and send it to someone building with agents.<br><br>
  <sub>Built in the open by <a href="https://www.aievolutionpolska.pl/">AI Evolution Polska</a> · <a href="LICENSE">MIT</a> · Independent community project, not affiliated with Nous Research</sub>
</p>
