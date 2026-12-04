"""Create or inspect a standalone workspace for AI assistants."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import sys

SOURCE = Path(__file__).resolve().parent
SKILLS = (
    "workspace-intake", "workspace-verify", "workspace-handoff", "workspace-memory",
    "workspace-plan", "workspace-research", "workspace-docs", "workspace-git-review",
    "workspace-report", "workspace-dreaming", "workspace-coordinate", "workspace-automation-plan",
    "workspace-design", "workspace-marketing", "workspace-reels", "workspace-meta-ads",
    "workspace-seo", "workspace-build", "workspace-step-beyond",
    "workspace-codex-cli", "workspace-agent-cli", "workspace-continuity",
    "workspace-skill-scout", "workspace-grill", "workspace-knowledge",
)
DIRECTORIES = ("projects", "output", "evidence", "reports", "learning", "local")
FILES = (
    ".gitignore", "START_HERE.md", "ACTIVE_CONTEXT.md", "TASKS.md",
    "BOOTSTRAP.md", "SKILL_CATALOG.md", "PROJECT_MEMORY.md",
    "memory/FACTS.md", "templates/task.md", "templates/handoff.md", "templates/decision.md",
    "GUIDE.md", "SKILL_MAP.md", "memory/DECISIONS.md", "memory/ACTIVITY.json",
    "templates/activity.md", "templates/report.md", "templates/learning-proposal.md",
    "tools/review.py", "examples/review-loop/activity.json", "examples/review-loop/evidence-a.md",
    "examples/review-loop/evidence-b.md", "examples/review-loop/evidence-c.md",
    "examples/community-garden/brief.md", "examples/community-garden/source-notes.md",
    "examples/community-garden/expected-handoff.md",
) + tuple(f".hermes/skills/{name}/{file}" for name in SKILLS
          for file in ("SKILL.md", "LICENSE", "references/example.md"))
# These notes belong to the user and may be replaced or removed after onboarding.
OPTIONAL_AFTER_INIT = {
    "ACTIVE_CONTEXT.md", "TASKS.md", "memory/FACTS.md", "memory/DECISIONS.md", "memory/ACTIVITY.json",
}


def git(*args):
    # Don't honor ambient work-tree/index overrides or user Git templates.
    env = {key: value for key, value in os.environ.items() if not key.upper().startswith("GIT_")}
    env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull)
    return subprocess.run(["git", *args], check=True, capture_output=True, text=True, env=env, timeout=20)


def target_for_init(raw):
    path = raw.expanduser().absolute()
    if path.exists() or path.is_symlink():
        raise ValueError(f"target already exists: {path}; choose a new directory")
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


def init(raw, dry_run, no_git):
    target = target_for_init(raw)
    if not no_git and shutil.which("git") is None:
        raise ValueError("Git is required and was not found on PATH")
    files = payloads()
    if dry_run:
        print(f"Preview only: {target}" + (" (no Git)" if no_git else " (will also run local git init)"))
        for name in DIRECTORIES:
            print(f"directory: {name}/")
        for name in sorted(files):
            print(f"+ {name}")
        return
    target.mkdir(mode=0o700)
    try:
        for name in DIRECTORIES:
            (target / name).mkdir()
        for name, data in files.items():
            dest = target / name
            dest.parent.mkdir(parents=True, exist_ok=True)
            with dest.open("xb") as stream:
                stream.write(data)
        if not no_git:
            git("-C", str(target), "init", "--template=", "-q")
    except (OSError, subprocess.SubprocessError) as exc:
        raise ValueError(f"setup stopped; inspect the new partial directory at {target}: {exc}") from exc
    print(f"Created workspace: {target}\nRead START_HERE.md and BOOTSTRAP.md before connecting your agent.")


def doctor(raw, no_git):
    target = raw.expanduser().resolve()
    missing = [name for name in FILES if name not in OPTIONAL_AFTER_INIT and not regular(target, name)]
    missing += [f"{name}/" for name in DIRECTORIES if not regular(target, name, directory=True)]
    if missing:
        raise ValueError("missing or linked workspace paths: " + ", ".join(missing))
    if not no_git:
        dotgit = target / ".git"
        if dotgit.is_symlink() or not dotgit.is_dir():
            raise ValueError("workspace is not its own Git root; use --no-git for a plain folder")
        top = git("-C", str(target), "rev-parse", "--show-toplevel").stdout.strip()
        if Path(top).resolve() != target:
            raise ValueError("workspace is not its own Git root")
    print(f"Workspace structure OK: {target}\nHermes installation, project trust and provider credentials were not checked.")


def bootstrap(skill):
    if skill not in SKILLS:
        raise ValueError(f"unknown skill: {skill}")
    prefix = f".hermes/skills/{skill}/"
    names = ("SKILL.md", "references/example.md")
    files = payloads(tuple(prefix + name for name in names))
    print("Use the skill below with the brief I supply. Return drafts labelled by filename "
          "under output/<task-id>/, with evidence or unverified checks under evidence/<task-id>/. "
          "Do not claim any files were written. Do not publish or change accounts.")
    for name in names:
        print(f"\n--- {name} ---\n{files[prefix + name].decode('utf-8').strip()}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    create = commands.add_parser("init", help="create a workspace in a new directory")
    check = commands.add_parser("doctor", help="check workspace structure without changing it")
    packet = commands.add_parser("bootstrap", help="print a portable skill prompt for a chat-only assistant")
    packet.add_argument("--skill", required=True, choices=SKILLS)
    for sub in (create, check):
        sub.add_argument("target", type=Path)
        sub.add_argument("--no-git", action="store_true", help="use a plain folder without Git")
    create.add_argument("--dry-run", action="store_true", help="preview file destinations; no writes")
    args = parser.parse_args()
    try:
        if args.command == "init":
            init(args.target, args.dry_run, args.no_git)
        elif args.command == "doctor":
            doctor(args.target, args.no_git)
        else:
            bootstrap(args.skill)
    except (OSError, RuntimeError, ValueError, subprocess.SubprocessError) as exc:
        print(f"workspace: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
