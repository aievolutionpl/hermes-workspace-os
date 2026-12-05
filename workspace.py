"""Create, upgrade or inspect a standalone workspace for AI assistants."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

VERSION = "2.3.0"
SOURCE = Path(__file__).resolve().parent
SKILL_ROOT = ".agents/skills"
CLAUDE_ROOT = ".claude/skills"
LEGACY_ROOT = ".hermes/skills"
STATE = ".workspace"
MANIFEST = f"{STATE}/manifest.json"
SKILLS = (
    "workspace-intake", "workspace-verify", "workspace-handoff", "workspace-memory",
    "workspace-plan", "workspace-research", "workspace-docs", "workspace-git-review",
    "workspace-report", "workspace-dreaming", "workspace-coordinate", "workspace-automation-plan",
    "workspace-design", "workspace-marketing", "workspace-reels", "workspace-meta-ads",
    "workspace-seo", "workspace-build", "workspace-step-beyond",
    "workspace-codex-cli", "workspace-agent-cli", "workspace-continuity",
    "workspace-skill-scout", "workspace-grill", "workspace-knowledge", "workspace-company-brain",
    "workspace-restructure", "workspace-ci-triage", "workspace-backlog-triage",
    "workspace-campaign-measurement",
    "workspace-humanizer", "workspace-improve", "workspace-ad-creative",
    "workspace-social-content", "workspace-visual-qa", "workspace-router",
)
SKILL_FILES = ("SKILL.md", "LICENSE", "references/example.md")
DIRECTORIES = ("projects", "output", "evidence", "reports", "learning", "local")
FILES = (
    ".gitignore", "AGENTS.md", "CLAUDE.md", "START_HERE.md", "ACTIVE_CONTEXT.md", "TASKS.md",
    "BOOTSTRAP.md", "SKILL_CATALOG.md", "PROJECT_MEMORY.md",
    "memory/FACTS.md", "templates/task.md", "templates/handoff.md", "templates/decision.md",
    "GUIDE.md", "SKILL_MAP.md", "memory/DECISIONS.md", "memory/ACTIVITY.json",
    "templates/activity.md", "templates/report.md", "templates/learning-proposal.md",
    "tools/review.py", "tools/check.py", "tools/index.py", "tools/route.py", "ROUTER.md", "templates/CONTEXT.md",
    "examples/review-loop/activity.json", "examples/review-loop/evidence-a.md",
    "examples/review-loop/evidence-b.md", "examples/review-loop/evidence-c.md",
    "examples/community-garden/brief.md", "examples/community-garden/source-notes.md",
    "examples/community-garden/expected-handoff.md",
) + tuple(f"{SKILL_ROOT}/{name}/{file}" for name in SKILLS for file in SKILL_FILES)
# These notes belong to the user and may be replaced or removed after onboarding.
OPTIONAL_AFTER_INIT = {
    "ACTIVE_CONTEXT.md", "TASKS.md", "memory/FACTS.md", "memory/DECISIONS.md", "memory/ACTIVITY.json",
}
OPTIONS = ("claude", "gemini", "track_memory")
ALLOWLIST_MARK = "# @@SKILL_ALLOWLIST@@"
LOCAL_STATE = re.compile(r"# >>> local-state\n.*?# <<< local-state\n", re.S)
TRIGGER = re.compile(r"\bUse (?:when|before|after|for|at)\b", re.I)
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
SECRETS = {
    "private key": re.compile(rb"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    "AWS access key": re.compile(rb"\bAKIA[0-9A-Z]{16}\b"),
    "GitHub token": re.compile(rb"\b(?:ghp|gho|ghs|ghu|github_pat)_[A-Za-z0-9_]{20,}"),
    "OpenAI or Anthropic key": re.compile(rb"\bsk-(?:ant-|proj-)?[A-Za-z0-9_-]{20,}"),
    "Slack token": re.compile(rb"\bxox[abprs]-[A-Za-z0-9-]{10,}"),
    "Google API key": re.compile(rb"\bAIza[0-9A-Za-z_-]{35}\b"),
}


def git(*args):
    # Don't honor ambient work-tree/index overrides or user Git templates.
    env = {key: value for key, value in os.environ.items() if not key.upper().startswith("GIT_")}
    env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull)
    return subprocess.run(["git", *args], check=True, capture_output=True, text=True, env=env, timeout=20)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def target_for_init(raw):
    path = raw.expanduser().absolute()
    if path.exists() or path.is_symlink():
        raise ValueError(f"target already exists: {path}; choose a new directory or use upgrade")
    target = path.resolve()
    hermes_homes = [Path.home() / ".hermes"]
    if os.environ.get("HERMES_HOME"):
        hermes_homes.append(Path(os.environ["HERMES_HOME"]).expanduser())
    if any(target.is_relative_to(home.resolve()) for home in hermes_homes):
        raise ValueError("choose a destination outside Hermes home")
    if target.is_relative_to(SOURCE):
        raise ValueError("choose a destination outside this starter checkout")
    if not target.parent.is_dir():
        raise ValueError(f"parent directory must already exist: {target.parent}")
    return target


def regular(base, name, *, directory=False):
    path = base / name
    return (path.is_dir() if directory else path.is_file()) and not any(
        part.is_symlink() for part in (path, *path.parents) if part != base and part.is_relative_to(base)
    )


def no_links(base, name):
    """True when no existing component of base/name is a symlink."""
    return not any(part.is_symlink() for part in (base / name, *(base / name).parents)
                   if part != base and part.is_relative_to(base))


def payloads(names=FILES):
    base = SOURCE / "starter"
    if base.is_symlink():
        raise ValueError("starter must be a regular shipped directory")
    result = {}
    for name in names:
        if not regular(base, name):
            raise ValueError(f"expected a regular shipped file: {name}")
        result[name] = (base / name).read_bytes()
    return result


def render_gitignore(data, track_memory):
    text = data.decode("utf-8")
    if ALLOWLIST_MARK not in text or not LOCAL_STATE.search(text):
        raise ValueError("starter .gitignore is missing its generated sections")
    lines = []
    for root in (SKILL_ROOT, CLAUDE_ROOT):
        top = root.split("/")[0]
        lines += [f"{top}/", f"!/{top}/", f"/{top}/*", f"!/{root}/", f"/{root}/*"]
        lines += [f"!/{root}/{name}/" for name in SKILLS]
    text = text.replace(ALLOWLIST_MARK, "\n".join(lines))
    if track_memory:
        text = LOCAL_STATE.sub("", text)
    return text.encode("utf-8")


def rendered(options):
    """Every file the workspace should contain for these options, as bytes."""
    files = payloads()
    files[".gitignore"] = render_gitignore(files[".gitignore"], options.get("track_memory", False))
    if options.get("gemini"):
        files["GEMINI.md"] = b"@./AGENTS.md\n"  # one-line pointer, never a second copy
    if options.get("claude"):
        for name in SKILLS:
            for file in SKILL_FILES:
                files[f"{CLAUDE_ROOT}/{name}/{file}"] = files[f"{SKILL_ROOT}/{name}/{file}"]
    return files


def manifest_bytes(options, files):
    data = {"version": VERSION, "options": options,
            "files": {name: digest(data) for name, data in sorted(files.items())}}
    return (json.dumps(data, indent=2, sort_keys=True) + "\n").encode("utf-8")


def read_manifest(target):
    if not no_links(target, MANIFEST):
        raise ValueError(f"{MANIFEST} must be a regular file")
    path = target / MANIFEST
    if not path.exists():
        return None
    if not path.is_file():
        raise ValueError(f"{MANIFEST} must be a regular file")
    try:
        data = json.loads(path.read_bytes())
        if not isinstance(data, dict) or not isinstance(data.get("version"), str):
            raise ValueError
        files, options = data.get("files"), data.get("options")
        if not isinstance(files, dict) or not isinstance(options, dict):
            raise ValueError
        if not all(isinstance(value, str) and re.fullmatch(r"[a-f0-9]{64}", value)
                   for value in files.values()):
            raise ValueError
        if any(key in options and not isinstance(options[key], bool) for key in OPTIONS):
            raise ValueError
    except ValueError as exc:
        raise ValueError(f"unreadable {MANIFEST}; restore or repair the manifest before upgrading") from exc
    return data


def write_file(target, name, data, *, exclusive=False):
    if not no_links(target, name):
        raise ValueError(f"refusing to write through a symlink: {name}")
    dest = target / name
    dest.parent.mkdir(parents=True, exist_ok=True)
    if exclusive:
        with dest.open("xb") as stream:
            stream.write(data)
        return
    # An exclusively created temp file can't follow or truncate anything already at that path.
    handle, temp = tempfile.mkstemp(dir=dest.parent, prefix=f".{dest.name}.", suffix=".tmp")
    try:
        with os.fdopen(handle, "wb") as stream:
            stream.write(data)
        os.replace(temp, dest)
    except BaseException:
        Path(temp).unlink(missing_ok=True)
        raise


def legacy_hashes():
    """Hashes of files shipped by 1.x releases; lets upgrade tell untouched files from user edits."""
    path = SOURCE / "history" / "1.x.json"
    if not regular(SOURCE, "history/1.x.json"):
        return {}
    files = json.loads(path.read_bytes()).get("files", {})
    # 1.x kept skills in .hermes/skills; their content now ships under .agents/skills.
    return {name.replace(f"{LEGACY_ROOT}/", f"{SKILL_ROOT}/", 1): value for name, value in files.items()}


def init(raw, dry_run, no_git, options):
    target = target_for_init(raw)
    if not no_git and shutil.which("git") is None:
        raise ValueError("Git is required and was not found on PATH")
    files = rendered(options)
    if dry_run:
        flags = [label for label, on in (("no Git", no_git), ("Claude Code mirror", options["claude"]),
                                         ("Gemini pointer", options["gemini"]),
                                         ("memory tracked in Git", options["track_memory"])) if on]
        print(f"Preview only: {target}" + (f" ({', '.join(flags)})" if flags else " (will also run local git init)"))
        for name in DIRECTORIES:
            print(f"directory: {name}/")
        for name in sorted([*files, MANIFEST]):
            print(f"+ {name}")
        return
    target.mkdir(mode=0o700)
    try:
        for name in DIRECTORIES:
            (target / name).mkdir()
        for name, data in files.items():
            write_file(target, name, data, exclusive=True)
        write_file(target, MANIFEST, manifest_bytes(options, files), exclusive=True)
        if not no_git:
            git("-C", str(target), "init", "--template=", "-q")
    except (OSError, subprocess.SubprocessError) as exc:
        raise ValueError(f"setup stopped; inspect the new partial directory at {target}: {exc}") from exc
    print(f"Created workspace {VERSION}: {target}\nRead START_HERE.md, then AGENTS.md is loaded by most agents automatically.")


def upgrade(raw, dry_run, requested):
    target = raw.expanduser().resolve()
    if not target.is_dir() or not regular(target, "START_HERE.md"):
        raise ValueError(f"not a workspace (START_HERE.md missing): {target}")
    if target.is_relative_to(SOURCE):
        raise ValueError("this is inside the starter checkout; point upgrade at a created workspace")
    manifest = read_manifest(target)
    recorded = manifest["files"] if manifest else legacy_hashes()
    options = dict(manifest["options"]) if manifest else {}
    options = {key: bool(options.get(key)) or requested[key] for key in OPTIONS}
    files = rendered(options)
    plan = {"add": [], "update": [], "keep": [], "conflict": [], "skip": []}
    for name, data in sorted(files.items()):
        new = digest(data)
        if not no_links(target, name):
            plan["conflict"].append(name)
            continue
        dest = target / name
        if not dest.exists():
            if name in OPTIONAL_AFTER_INIT and name in recorded:
                plan["skip"].append(name)  # the user removed their own note
            else:
                plan["add"].append(name)
            continue
        current = digest(dest.read_bytes()) if dest.is_file() else None
        if current == new:
            plan["keep"].append(name)
        elif current is not None and recorded.get(name) == current:
            plan["update"].append(name)
        elif name in OPTIONAL_AFTER_INIT:
            plan["skip"].append(name)  # the user's own board, context or memory
        else:
            plan["conflict"].append(name)
    legacy = [p.parent.name for p in (target / LEGACY_ROOT).glob("workspace-*/SKILL.md")]
    retired = sorted(set(recorded) - set(files))

    print(f"{'Preview' if dry_run else 'Upgrade'}: {target} "
          f"({manifest['version'] if manifest else 'unversioned'} -> {VERSION})")
    for label, key in (("+ add", "add"), ("~ update", "update"), ("! changed locally, kept", "conflict")):
        for name in plan[key]:
            print(f"{label}: {name}")
    if plan["conflict"]:
        print(f"New versions of locally changed files go to {STATE}/incoming/ for a manual merge.")
    for name in retired:
        print(f"- no longer shipped (left in place): {name}")
    if legacy:
        print(f"Legacy skills found in {LEGACY_ROOT}/ ({len(legacy)}). Skills now live in {SKILL_ROOT}/. "
              f"After checking you have no local edits there, remove {LEGACY_ROOT}/workspace-*/ yourself "
              "so agents do not see two copies.")
    print(f"unchanged: {len(plan['keep'])}, your own notes left as they are: {len(plan['skip'])}")
    if dry_run:
        return
    for name in plan["add"] + plan["update"]:
        write_file(target, name, files[name])
    for name in plan["conflict"]:
        write_file(target, f"{STATE}/incoming/{name}", files[name])
    # Record what is on disk now, so later upgrades can tell user edits from shipped content.
    # Files we did not write keep their last shipped hash, so user edits are never mistaken for ours.
    written = set(plan["add"] + plan["update"] + plan["keep"])
    state = {name: digest(files[name]) if name in written else recorded.get(name) or digest(files[name])
             for name in files}
    data = {"version": VERSION, "options": options, "files": dict(sorted(state.items()))}
    write_file(target, MANIFEST, (json.dumps(data, indent=2, sort_keys=True) + "\n").encode("utf-8"))
    for name in DIRECTORIES:
        if not (target / name).exists():
            (target / name).mkdir()
    print("Upgrade done. Review the changes (git diff) before committing.")


def frontmatter(text):
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---\n", 4)
    if end < 0:
        return None, text
    fields, parent = {}, None
    for line in text[4:end].splitlines():
        if not line.strip():
            continue
        if line.startswith("  ") and parent:
            key, _, value = line.strip().partition(":")
            fields[parent][key.strip()] = value.strip().strip('"')
            continue
        key, _, value = line.partition(":")
        value = value.strip()
        parent = key.strip() if not value else None
        fields[key.strip()] = {} if not value else value.strip('"')
    return fields, text[end + 5:]


def skill_problems(folder, name):
    """Agent Skills specification checks for one skill directory."""
    path = folder / "SKILL.md"
    if not path.is_file():
        return ["SKILL.md missing"]
    fields, body = frontmatter(path.read_text(encoding="utf-8"))
    if fields is None:
        return ["missing YAML frontmatter"]
    problems = []
    value = fields.get("name")
    if value != name or not NAME.fullmatch(name or "") or len(name) > 64:
        problems.append("name must match the folder and use lowercase letters, digits and single hyphens")
    description = fields.get("description")
    if not isinstance(description, str) or not 1 <= len(description) <= 1024:
        problems.append("description must be 1-1024 characters")
    elif not TRIGGER.search(description):
        problems.append("description should say when to use the skill ('Use when/before/after ...')")
    if "compatibility" in fields and not 1 <= len(str(fields["compatibility"])) <= 500:
        problems.append("compatibility must be 1-500 characters")
    if "metadata" in fields and not isinstance(fields["metadata"], dict):
        problems.append("metadata must be a mapping")
    if body.count("\n") >= 500:
        problems.append("SKILL.md body should stay under 500 lines")
    return problems


def scan_secrets(target):
    found = []
    skip = {".git", "node_modules", ".venv", "venv", "__pycache__"}
    for root, dirs, names in os.walk(target):
        dirs[:] = [d for d in dirs if d not in skip and not Path(root, d).is_symlink()]
        for file in names:
            path = Path(root, file)
            if path.is_symlink() or not path.is_file() or path.stat().st_size > 1_000_000:
                continue
            data = path.read_bytes()
            for label, pattern in SECRETS.items():
                if pattern.search(data):
                    found.append(f"{path.relative_to(target).as_posix()} ({label})")
                    break
    return found


def walk_problems(target):
    """Broken links and contract inputs, using the shipped (trusted) copy of tools/check.py."""
    if not regular(SOURCE / "starter", "tools/check.py"):
        return []
    import runpy
    broken, sizes, _ = runpy.run_path(str(SOURCE / "starter" / "tools" / "check.py"))["check"](target)
    return [f"walk test: {row}" for row in broken + sizes]


def doctor(raw, no_git):
    target = raw.expanduser().resolve()
    manifest = read_manifest(target)
    errors, warnings = [], []
    errors += [f"missing or linked: {name}" for name in FILES
               if name not in OPTIONAL_AFTER_INIT and not regular(target, name)]
    errors += [f"missing or linked: {name}/" for name in DIRECTORIES if not regular(target, name, directory=True)]
    for name in SKILLS:
        folder = target / SKILL_ROOT / name
        if folder.is_dir():
            errors += [f"{SKILL_ROOT}/{name}: {p}" for p in skill_problems(folder, name)]
    if regular(target, "memory/ACTIVITY.json"):
        try:
            if not isinstance(json.loads((target / "memory/ACTIVITY.json").read_bytes()), list):
                errors.append("memory/ACTIVITY.json must be a JSON array")
        except ValueError:
            errors.append("memory/ACTIVITY.json is not valid JSON")
    if manifest is None:
        warnings.append(f"no {MANIFEST}; run 'workspace.py upgrade' once to start version tracking")
    elif manifest.get("version") != VERSION:
        warnings.append(f"workspace is {manifest.get('version')}, starter is {VERSION}; run 'workspace.py upgrade'")
    if manifest and manifest["options"].get("claude"):
        for name in SKILLS:
            for file in SKILL_FILES:
                a, b = target / SKILL_ROOT / name / file, target / CLAUDE_ROOT / name / file
                if a.is_file() and (not b.is_file() or a.read_bytes() != b.read_bytes()):
                    warnings.append(f"{CLAUDE_ROOT}/{name}/{file} differs from {SKILL_ROOT}; run upgrade")
    if list((target / LEGACY_ROOT).glob("workspace-*/SKILL.md")):
        warnings.append(f"legacy copies in {LEGACY_ROOT}/workspace-*/; remove them after upgrading")
    if (target / STATE / "incoming").is_dir() and any((target / STATE / "incoming").rglob("*")):
        warnings.append(f"unmerged upgrade files in {STATE}/incoming/")
    for row in walk_problems(target):
        warnings.append(row)
    for hit in scan_secrets(target):
        errors.append(f"possible secret, move it out of the workspace: {hit}")
    if not no_git:
        dotgit = target / ".git"
        if dotgit.is_symlink() or not dotgit.is_dir():
            errors.append("workspace is not its own Git root; use --no-git for a plain folder")
        else:
            top = git("-C", str(target), "rev-parse", "--show-toplevel").stdout.strip()
            if Path(top).resolve() != target:
                errors.append("workspace is not its own Git root")
    for line in warnings:
        print(f"warning: {line}")
    if errors:
        raise ValueError("problems found:\n  " + "\n  ".join(errors))
    print(f"Workspace structure OK: {target}\nAgent installation, project trust and provider credentials were not checked.")


def check_skills():
    base = SOURCE / "starter" / SKILL_ROOT
    problems = [f"{name}: {p}" for name in SKILLS for p in skill_problems(base / name, name)]
    extra = sorted({p.name for p in base.iterdir() if p.is_dir()} - set(SKILLS))
    problems += [f"{name}: folder is not listed in SKILLS" for name in extra]
    if problems:
        raise ValueError("skill check failed:\n  " + "\n  ".join(problems))
    print(f"{len(SKILLS)} skills follow the Agent Skills specification.")


def bootstrap(skill):
    if skill not in SKILLS:
        raise ValueError(f"unknown skill: {skill}")
    prefix = f"{SKILL_ROOT}/{skill}/"
    names = ("SKILL.md", "references/example.md")
    files = payloads(tuple(prefix + name for name in names))
    print("Use the skill below with the brief I supply. Return drafts labelled by filename "
          "under output/<task-id>/, with evidence or unverified checks under evidence/<task-id>/. "
          "Do not claim any files were written. Do not publish or change accounts.")
    for name in names:
        print(f"\n--- {name} ---\n{files[prefix + name].decode('utf-8').strip()}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", action="version", version=VERSION)
    commands = parser.add_subparsers(dest="command", required=True)
    create = commands.add_parser("init", help="create a workspace in a new directory")
    update = commands.add_parser("upgrade", help="bring an existing workspace to this starter version")
    check = commands.add_parser("doctor", help="check workspace structure without changing it")
    commands.add_parser("check-skills", help="validate the bundled skills against the Agent Skills spec")
    packet = commands.add_parser("bootstrap", help="print a portable skill prompt for a chat-only assistant")
    packet.add_argument("--skill", required=True, choices=SKILLS)
    for sub in (create, update, check):
        sub.add_argument("target", type=Path)
    for sub in (create, check):
        sub.add_argument("--no-git", action="store_true", help="use a plain folder without Git")
    for sub in (create, update):
        sub.add_argument("--dry-run", action="store_true", help="preview changes; no writes")
        sub.add_argument("--claude", action="store_true", help=f"also mirror skills into {CLAUDE_ROOT}/ for Claude Code")
        sub.add_argument("--gemini", action="store_true", help="also add GEMINI.md, a one-line pointer to AGENTS.md")
        sub.add_argument("--track-memory", action="store_true",
                         help="let Git track the board, context, memory and evidence (private repos only)")
    args = parser.parse_args()
    try:
        if args.command == "init":
            init(args.target, args.dry_run, args.no_git, {key: getattr(args, key) for key in OPTIONS})
        elif args.command == "upgrade":
            upgrade(args.target, args.dry_run, {key: getattr(args, key) for key in OPTIONS})
        elif args.command == "doctor":
            doctor(args.target, args.no_git)
        elif args.command == "check-skills":
            check_skills()
        else:
            bootstrap(args.skill)
    except (OSError, RuntimeError, ValueError, subprocess.SubprocessError) as exc:
        print(f"workspace: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
