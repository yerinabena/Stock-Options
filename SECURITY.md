# Security Policy

## Supported version

The `main` branch is the single supported release line. All published reports
and alerts are generated from it; older branches are development artifacts and
receive no security maintenance.

## Reporting a vulnerability

Open a **private** GitHub security advisory (Repository → Security →
"Report a vulnerability") rather than a public issue. You can also contact the
owner (@yerinabena) directly. Expect an initial response within 7 days.

## In-scope

- The GitHub Actions workflows (`.github/workflows/`) — injection via untrusted
  input, permission scope, action pinning.
- The Python scripts (`scripts/`) — handling of untrusted API data
  (Yahoo/stockanalysis responses), path handling, subprocess usage.
- Data integrity: the sealed baseline (`data/baseline/`), drift guard, and the
  fail-closed verification chain.

## Out of scope

- Market-data accuracy of upstream providers.
- The optional Gmail delivery path's secrets themselves (report Gmail-side
  issues to Google); note the system is designed to run with **zero secrets**
  via the issue-delivery channel.

## Design guarantees (already enforced)

- All third-party Actions are **SHA-pinned**; Dependabot keeps the pins current.
- Workflows run with least-privilege `permissions` blocks.
- The verification chain is **fail-closed**: data-quality problems block
  signals and CI, they never become published alerts.
- The baseline is **append-only** with a one-way seal counter; drift against
  the seal is fatal by design.
