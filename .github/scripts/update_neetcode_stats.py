#!/usr/bin/env python3
"""Generate a small public progress summary from NeetCode GitHub Sync files.

Each unique problem directory is counted once, even when it contains multiple
submission attempts or language variants. The accuracy of a "solved" count
depends on NeetCode Sync being configured for Accepted-only submissions.
"""
from __future__ import annotations

import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "stats.json"
SUBMISSION_PATTERN = "submission-*.*"


def main() -> None:
    submission_files = [
        path for path in ROOT.rglob(SUBMISSION_PATTERN)
        if path.is_file() and ".git" not in path.parts
    ]

    # NeetCode stores submissions as <topic>/<problem>/<submission-file>.
    # Count distinct problem folders, not individual attempts.
    problem_dirs = {
        path.parent.relative_to(ROOT).as_posix()
        for path in submission_files
        if len(path.relative_to(ROOT).parts) >= 3
    }

    extensions = Counter(
        path.suffix.lower().lstrip(".") or "unknown"
        for path in submission_files
    )

    payload = {
        "schemaVersion": 1,
        "label": "NeetCode",
        "message": f"{len(problem_dirs)} problems tracked",
        "color": "0A66C2",
        "cacheSeconds": 300,
        "problemCount": len(problem_dirs),
        "submissionCount": len(submission_files),
        "languageBreakdown": dict(sorted(extensions.items())),
        "lastUpdatedUtc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "countingMethod": "unique problem folders containing synced submission files",
        "source": "NeetCode GitHub Sync",
    }

    OUTPUT.write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(
        f"Updated {OUTPUT.name}: {payload['problemCount']} unique problems, "
        f"{payload['submissionCount']} submission files"
    )


if __name__ == "__main__":
    main()
