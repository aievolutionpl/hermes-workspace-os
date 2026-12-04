"""Create or inspect a standalone Hermes Agent project workspace."""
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
)
FILES = (
    ".gitignore", "START_HERE.md", "ACTIVE_CONTEXT.md", "TASKS.md",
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


def payloads():
    base = SOURCE / "starter"
    if base.is_symlink():
        raise ValueError("starter must be a regular shipped directory")
    result = {}
    for name in FILES:
        file = base / name
        if not file.is_file() or any(p.is_symlink() for p in (file, *file.parents) if p != base and p.is_relative_to(base)):
            raise ValueError(f"expected a regular shipped file: {name}")
        result[name] = file.read_bytes()
    return result


def init(raw, dry_run):
    target = target_for_init(raw)
    if shutil.which("git") is None:
        raise ValueError("Git is required and was not found on PATH")
    files = payloads()
    if dry_run:
        print(f"Preview only: {target} (will also run local git init)")
        for name in sorted(files):
            print(f"+ {name}")
        return
    target.mkdir(mode=0o700)
    try:
        for name, data in files.items():
            dest = target / name
            dest.parent.mkdir(parents=True, exist_ok=True)
            with dest.open("xb") as stream:
                stream.write(data)
        git("-C", str(target), "init", "--template=", "-q")
    except (OSError, subprocess.SubprocessError) as exc:
        raise ValueError(f"setup stopped; inspect the new partial directory at {target}: {exc}") from exc
    print(f"Created workspace: {target}\nRead START_HERE.md in that directory before starting Hermes.")


def doctor(raw):
    target = raw.expanduser().resolve()
    missing = [name for name in FILES if name not in OPTIONAL_AFTER_INIT and not (target / name).is_file()]
    if missing:
        raise ValueError("missing required files: " + ", ".join(missing))
    top = git("-C", str(target), "rev-parse", "--show-toplevel").stdout.strip()
    if Path(top).resolve() != target:
        raise ValueError("workspace is not its own Git root")
    print(f"Workspace structure OK: {target}\nHermes installation, project trust and provider credentials were not checked.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    create = commands.add_parser("init", help="create a workspace in a new directory")
    check = commands.add_parser("doctor", help="check workspace structure without changing it")
    for sub in (create, check):
        sub.add_argument("target", type=Path)
    create.add_argument("--dry-run", action="store_true", help="preview file destinations; no writes")
    args = parser.parse_args()
    try:
        if args.command == "init":
            init(args.target, args.dry_run)
        else:
            doctor(args.target)
    except (OSError, RuntimeError, ValueError, subprocess.SubprocessError) as exc:
        print(f"workspace: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
