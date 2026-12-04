"""Preview project reports from an explicit, local activity journal."""

import argparse
from collections import defaultdict
from datetime import date, timedelta
import json
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]
WINDOWS = {"daily": 1, "weekly": 7, "dreaming": 30}
STATES = ("done", "blocked", "in-progress")
FIELDS = {"date", "task", "state", "summary", "evidence", "lesson"}
ID = re.compile(r"[a-zA-Z0-9][a-zA-Z0-9-]{0,39}")
FILE = re.compile(r"[a-zA-Z0-9_-]+(?:/[a-zA-Z0-9_-]+)*/[a-zA-Z0-9_-]+\.md")


def day(text):
    value = date.fromisoformat(text)
    if value.isoformat() != text:
        raise ValueError("use YYYY-MM-DD")
    return value


def regular_local(root, relative):
    path = root / relative
    for part in Path(relative).parts:
        root = root / part
        if root.is_symlink():
            raise ValueError(f"symlink not allowed: {relative}")
    if not path.is_file():
        raise ValueError(f"expected a regular file: {relative}")
    return path


def journal(root, demo):
    relative = "examples/review-loop/activity.json" if demo else "memory/ACTIVITY.json"
    path = regular_local(root, relative)
    with path.open("rb") as stream:
        data = stream.read(256_001)
    if len(data) > 256_000:
        raise ValueError("journal exceeds 256 KB; archive older entries locally")
    rows = json.loads(data)
    if not isinstance(rows, list):
        raise ValueError("journal must be a JSON array")
    seen = set()
    for index, row in enumerate(rows, 1):
        if not isinstance(row, dict) or set(row) != FIELDS or not all(isinstance(v, str) for v in row.values()):
            raise ValueError(f"entry {index}: expected exactly six string fields")
        if not ID.fullmatch(row["task"]) or row["state"] not in STATES:
            raise ValueError(f"entry {index}: invalid task ID or state")
        if row["lesson"] and not ID.fullmatch(row["lesson"]):
            raise ValueError(f"entry {index}: invalid lesson key")
        text = row["summary"]
        if not text.strip() or len(text) > 180 or not text.isprintable():
            raise ValueError(f"entry {index}: summary must be 1–180 printable characters")
        reference = row["evidence"]
        prefix = "examples/review-loop/" if demo else "evidence/"
        if not reference.startswith(prefix) or not FILE.fullmatch(reference):
            raise ValueError(f"entry {index}: expected a Markdown evidence path under {prefix}")
        regular_local(root, reference)
        row["date"] = day(row["date"])
        key = (row["date"], row["task"])
        if key in seen:
            raise ValueError(f"entry {index}: duplicate day and task")
        seen.add(key)
    return sorted(rows, key=lambda row: (row["date"], row["task"]))


def render(rows, mode, through):
    start = through - timedelta(days=WINDOWS[mode] - 1)
    selected = [row for row in rows if start <= row["date"] <= through]
    lines = [f"{mode.title()} preview: {start} to {through} (inclusive)",
             "Local journal only. References exist; their contents were not verified."]
    if not selected:
        return "\n".join(lines + ["No entries in this window. This does not prove no work occurred."])
    if mode == "dreaming":
        groups = defaultdict(dict)
        for row in selected:
            if row["lesson"]:
                groups[row["lesson"]][row["task"]] = row["evidence"]
        lines.append("Candidates only: review evidence and approve any change separately.")
        for lesson, tasks in sorted(groups.items()):
            if len(set(tasks.values())) >= 2:
                refs = "; ".join(f"{task}: {ref}" for task, ref in sorted(tasks.items()))
                lines.append(f"- {lesson}: {refs}")
        if len(lines) == 3:
            lines.append("No lesson has distinct evidence from at least two tasks.")
    else:
        latest = {row["task"]: row for row in selected}
        counts = {state: sum(row["state"] == state for row in latest.values()) for state in STATES}
        lines.append("Latest recorded state per task in this window: " + ", ".join(
            f"{state}={count}" for state, count in counts.items()))
        for task, row in sorted(latest.items()):
            lines.append(f"- {task} [{row['state']}] {row['summary']} (evidence: {row['evidence']})")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=WINDOWS)
    parser.add_argument("--through", metavar="YYYY-MM-DD", help="last day, defaults to today's local date")
    parser.add_argument("--demo", action="store_true", help="use the bundled fictional journal")
    args = parser.parse_args()
    try:
        through = day(args.through) if args.through else date.today()
        print(render(journal(ROOT, args.demo), args.mode, through))
    except (OSError, OverflowError, ValueError) as exc:
        parser.exit(1, f"review: {exc}\n")


if __name__ == "__main__":
    main()