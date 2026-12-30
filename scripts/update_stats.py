#!/usr/bin/env python3
"""Regenerate the review-statistics block in the PaperAudits README.

Source of truth: the paper-audit pipeline's finalized run records
(``~/AI/paper-audit-pipeline/runs/*/run.json``). Each run is one task row:
the search area(s) recorded in ``areas`` plus the run's creation date.
A paper counts as *reviewed* when its record carries a recognized peer-review
decision (``accept``, ``minor revisions``, ``major revisions`` or ``reject``);
it counts as *major revisions* when that decision is ``major revisions``.

The script rewrites only the text between ``<!-- STATS:START -->`` and
``<!-- STATS:END -->`` in README.md and is idempotent: running it twice
produces no diff. Rows are ordered deterministically (run ``created_at``,
then run id), so the output does not depend on filesystem order.

Usage:
    python3 scripts/update_stats.py
    python3 scripts/update_stats.py --runs-dir /path/to/paper-audit-pipeline/runs
    python3 scripts/update_stats.py --readme README.md

The runs directory can also be set with the PAPER_AUDIT_RUNS environment
variable. Exit status is non-zero if the README markers are missing or no
usable run records are found.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

START_MARKER = "<!-- STATS:START -->"
END_MARKER = "<!-- STATS:END -->"
DECISIONS = {"accept", "minor revisions", "major revisions", "reject"}


def default_runs_dir() -> Path:
    env = os.environ.get("PAPER_AUDIT_RUNS")
    if env:
        return Path(env).expanduser()
    return Path("~/AI/paper-audit-pipeline/runs").expanduser()


def load_tasks(runs_dir: Path) -> list[dict]:
    tasks = []
    for run_file in sorted(runs_dir.glob("*/run.json")):
        try:
            run = json.loads(run_file.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            print(f"warning: skipping {run_file}: {exc}", file=sys.stderr)
            continue
        papers = run.get("papers") or {}
        reviewed = 0
        major = 0
        for paper in papers.values():
            decision = str(paper.get("decision") or "").strip().lower()
            if decision not in DECISIONS:
                continue
            reviewed += 1
            if decision == "major revisions":
                major += 1
        if reviewed == 0:
            continue
        areas = run.get("areas") or []
        label = "; ".join(str(a).strip() for a in areas if str(a).strip())
        if not label:
            label = str(run.get("name") or run.get("id") or run_file.parent.name)
        created = str(run.get("created_at") or "")
        date = created[:10]
        title = f"{label} ({date})" if date else label
        tasks.append(
            {
                "sort_key": (created or "9999", str(run.get("id") or run_file.parent.name)),
                "title": title,
                "reviewed": reviewed,
                "major": major,
            }
        )
    tasks.sort(key=lambda t: t["sort_key"])
    return tasks


def render_stats(tasks: list[dict]) -> str:
    lines = [
        START_MARKER,
        "| Task | Papers reviewed | Major revisions |",
        "|---|---|---|",
    ]
    for task in tasks:
        title = task["title"].replace("|", "\\|")
        lines.append(f"| {title} | {task['reviewed']} | {task['major']} |")
    total_reviewed = sum(t["reviewed"] for t in tasks)
    total_major = sum(t["major"] for t in tasks)
    lines.append(f"| **Total** | **{total_reviewed}** | **{total_major}** |")
    lines.append(END_MARKER)
    return "\n".join(lines)


def update_readme(readme_path: Path, stats: str) -> bool:
    text = readme_path.read_text(encoding="utf-8")
    start = text.find(START_MARKER)
    end = text.find(END_MARKER)
    if start == -1 or end == -1 or end < start:
        raise SystemExit(
            f"error: README markers {START_MARKER} / {END_MARKER} not found in {readme_path}"
        )
    end += len(END_MARKER)
    new_text = text[:start] + stats + text[end:]
    if new_text == text:
        return False
    readme_path.write_text(new_text, encoding="utf-8")
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--readme",
        default=str(Path(__file__).resolve().parent.parent / "README.md"),
        help="path to README.md (default: repo README next to scripts/)",
    )
    parser.add_argument(
        "--runs-dir",
        default=str(default_runs_dir()),
        help="paper-audit pipeline runs directory (default: ~/AI/paper-audit-pipeline/runs)",
    )
    args = parser.parse_args()

    runs_dir = Path(args.runs_dir).expanduser()
    if not runs_dir.is_dir():
        print(f"error: runs directory not found: {runs_dir}", file=sys.stderr)
        return 1

    tasks = load_tasks(runs_dir)
    if not tasks:
        print(f"error: no reviewed papers found under {runs_dir}", file=sys.stderr)
        return 1

    readme_path = Path(args.readme)
    changed = update_readme(readme_path, render_stats(tasks))
    total_reviewed = sum(t["reviewed"] for t in tasks)
    total_major = sum(t["major"] for t in tasks)
    state = "updated" if changed else "unchanged"
    print(
        f"{readme_path}: {state} — {len(tasks)} tasks, "
        f"{total_reviewed} papers reviewed, {total_major} major revisions"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
