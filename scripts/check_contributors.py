#!/usr/bin/env python3
"""Report local Git commit and contributor statistics for RichpayAssetTwin."""

from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


def _git_lines(*args: str) -> list[str]:
    output = subprocess.check_output(
        ["git", *args],
        cwd=REPO_ROOT,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    return [line for line in output.splitlines() if line.strip()]


def collect_stats() -> dict[str, int]:
    """Return commit and author counts from the local Git history."""
    commits = int(_git_lines("rev-list", "--count", "HEAD")[0])
    author_names = len(_git_lines("shortlog", "-sn", "--all"))
    author_emails = len(_git_lines("shortlog", "-sne", "--all"))
    return {
        "commits": commits,
        "author_names": author_names,
        "author_emails": author_emails,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    args = parser.parse_args()

    stats = collect_stats()
    if args.json:
        print(json.dumps(stats, indent=2))
    else:
        print(f"Total commits (HEAD): {stats['commits']}")
        print(f"Unique author display names: {stats['author_names']}")
        print(f"Unique author name/email pairs: {stats['author_emails']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
