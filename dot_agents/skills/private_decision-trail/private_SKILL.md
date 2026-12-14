---
name: decision-trail
description: Keep an append-only decision log when explicitly requested or when an unattended effort needs a separate chronology.
---

# Decision trail

One canonical log per effort. Append-only. A wrong call gets a new row that supersedes it.

## Format

A TSV with the header in [references/decision-log-template.tsv](references/decision-log-template.tsv): `ts`, `phase`, `decision`, `why`, `evidence`, `result`.

- `decision`: what was chosen or done, one line, plain words.
- `why`: the reason a teammate would accept.
- `evidence`: a pointer, never prose. Commit SHA, PR number, `file:line`, artifact path, delegate `taskId`.
- `result`: `tests green`, `preview pass`, `reverted`, `BLOCKED: <what>`, `open`.

Append with `scripts/log.sh <logfile> <phase> <decision> <why> <evidence> <result>`. It stamps `ts`, writes the header on first use, and keeps cells single-line.

## What gets a row

Log consequential decisions, pivots, blockers and verification results. Include worker identifiers when needed to resume a task. Point to existing records instead of copying them.

## Where it lives

- Single-thread work: `.audit/<task-slug>.tsv` in the work dir, not committed.
- For shared work, keep the TSV on the work branch and link it from the PR when authorized. If the PR or plan already provides the needed history, use that record alone.

## Rules

- Append only.
- A row written before the evidence exists carries `result: open` and gets a superseding row later.
- Before hand-off, read the last rows against what happened this run. Add rows for any fork or revert that shaped the work but is missing. Never edit history.
