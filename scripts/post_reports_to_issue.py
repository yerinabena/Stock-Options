"""Post the Friday report package to the tracking issue (no-secrets delivery).

The Gmail path needs two repo secrets (GMAIL_ADDRESS / GMAIL_APP_PASSWORD).
This script is the fallback channel that needs NOTHING: it comments the
executive summary plus the full double-bottom report on the weekly tracking
issue and links every committed ledger file at the run's commit, so the
package is readable in any browser even when email is not configured.

Runs inside the etf-sma-monitor workflow (GH_TOKEN + issues: write).
DRY_RUN=1 prints the comment instead of posting.
"""

from __future__ import annotations

import os
import subprocess
import sys
from datetime import date, datetime, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from email_report import REPORTS, executive_summary, load_reports  # noqa: E402

TRACKING_TITLE = "ETF 50-SMA weekly monitor log"  # mirrors etf_sma_monitor.py
MAX_COMMENT_CHARS = 60_000  # GitHub comment limit is 65,535


def find_tracking_issue() -> str | None:
    result = subprocess.run(
        [
            "gh", "issue", "list",
            "--repo", os.environ["GITHUB_REPOSITORY"],
            "--state", "open",
            "--search", f"in:title {TRACKING_TITLE}",
            "--json", "number,title",
            "--jq", '.[] | select(.title == "' + TRACKING_TITLE + '") | .number',
        ],
        capture_output=True, text=True,
    )
    numbers = [l.strip() for l in result.stdout.splitlines() if l.strip()]
    return numbers[0] if numbers else None


def create_tracking_issue() -> str:
    result = subprocess.run(
        [
            "gh", "issue", "create",
            "--repo", os.environ["GITHUB_REPOSITORY"],
            "--title", TRACKING_TITLE,
            "--body", "Weekly monitor log (created by the Friday report package).",
        ],
        capture_output=True, text=True,
    )
    if result.returncode != 0:
        raise RuntimeError("could not create tracking issue: " + result.stderr)
    return result.stdout.strip().rsplit("/", 1)[-1]


def build_comment() -> str:
    repo = os.environ["GITHUB_REPOSITORY"]
    sha = os.environ.get("GITHUB_SHA", "main")
    lines = [
        "## 📦 Friday report package — "
        + datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
        "",
        "_Delivered here because email delivery is not configured "
        "(GMAIL_ADDRESS / GMAIL_APP_PASSWORD secrets absent). Email activates "
        "automatically once the secrets are set._",
        "",
        executive_summary(load_reports()),
        "### Committed ledger files (click to read at this run's commit)",
        "",
    ]
    for filename, description in REPORTS:
        lines.append(
            f"- [{filename}]"
            f"(https://github.com/{repo}/blob/{sha}/{filename}) — {description}"
        )
    db_path = REPO_ROOT / "double_bottom_report.md"
    if db_path.exists():
        lines += ["", "---", "", db_path.read_text()]
    x2w_path = REPO_ROOT / "sma200x2w_report.md"
    if x2w_path.exists():
        lines += ["", "---", "", x2w_path.read_text()]
    comment = "\n".join(lines)
    if len(comment) > MAX_COMMENT_CHARS:
        comment = (
            comment[:MAX_COMMENT_CHARS]
            + "\n\n…(truncated — full double_bottom_report.md is committed to the repo)"
        )
    return comment


def main() -> int:
    comment = build_comment()
    if os.environ.get("DRY_RUN"):
        print(comment)
        return 0
    number = find_tracking_issue() or create_tracking_issue()
    subprocess.run(
        ["gh", "issue", "comment", number, "--repo", os.environ["GITHUB_REPOSITORY"], "--body", comment],
        check=True, capture_output=True, text=True,
    )
    print(f"posted Friday report package to issue #{number}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
