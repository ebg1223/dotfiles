---
name: review-loop
description: >-
  Check, repair and re-review a PR or stack for merge readiness when the user requests that work. For a review alone, give read-only findings.
---

# Review loop

## Scope first

A request to review, inspect or audit alone means read-only findings in chat. Inspect the requested diff and available checks. Use the [finding format](reviewer-brief.md#report). Leave files, PR state and public threads unchanged. Stop here for read-only work.

For authorized PR repair, stay within the requested scope. For merge readiness, run the full loop below. Verify ownership before writes. Respect the user's permissions for comments on other people's PRs. Preserve intentional drafts unless making them ready is in scope. Merge only with explicit authorization.

## Establish the revision

1. Read the PR and its actual target branch, base SHA and head SHA. If a new PR is in scope, follow [opening a PR](../work/playbooks/opening-a-pr.md) once. For a stack, each child targets its parent branch.
2. Fetch the required revisions from their actual remotes as needed. Verify that the checkout matches the PR head before running checks. Compute `git merge-base <base-sha> <head-sha>`. Review `git diff <merge-base> <head-sha>`. Refresh both revisions each round and after changes to a parent PR.
3. Before counting a review round, exercise the affected behavior on this head. Record the command or surface and result. For a purely mechanical change, explain which checks establish equivalence. If blocked, continue other useful checks and report the gap. Never claim a blocked gate passed.

## Review the current head

- Follow the reviewer selection rules in `~/.agents/reference/models.md`. Give each reviewer a fresh [read-only brief](reviewer-brief.md). Include earlier rulings, fixes and open concerns. Record missing independent coverage.
- Independently read every changed file. Start with the previous fixes, then check the full diff and affected callers. Test old clients, rollout behavior and failure paths when relevant.
- Inspect CI, failed job logs, reviews and comments. Match each result to the correct head. Ignore obsolete notifications, skip notices and automated preview links.
- Verify findings yourself before rating severity. For a confirmed defect introduced or exposed here, check for related instances in scope. Explain declines using evidence. Record pre-existing or out-of-scope issues separately. Ask only for unresolved user decisions and keep working on the rest.

## Repair and repeat

1. Send only verified findings for repair. Cover distinct defects with tests that fail on the preceding revision where practical. If two fixes fail for the same reason, revisit the assumption before another patch.
2. Run relevant CI checks locally and repeat the affected behavior. Check the remote head before pushing. Reply on actionable threads within authorization with the fix SHA or disposition. Record verification and remaining risks in the PR when authorized.
3. Start a new round on a changed revision. After a verified critical finding in round 1, request the additional independent review once on the first repaired head, alongside that round's normal reviewer. Recheck eligibility after repairs.
4. A clean round requires no outstanding repairs or decisions, verified independent coverage, green required checks and a disposition for every actionable thread. If permission for a required reply is missing, report it. Follow host watch rules for pending checks. Stop after four rounds and report anything still open.

Hand off with PR link, reviewed head, results, remaining gaps and CI status. If a merge was authorized, recheck readiness and pin the merge to the reviewed head.
