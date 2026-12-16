---
name: full-stop
description: Use only for an explicit full stop PR workflow request. Ignore rhetorical emphasis and requests to halt.
---

# Full Stop

Complete the task end-to-end until the PR is ready for the user to merge. Never
merge it.

## Permissions

Follow AGENTS.md and the host's tool rules throughout. Verify the PR owner,
default branch and local changes first. Work on the user's task branch.
For a rebase, follow the [modernize](../modernize/SKILL.md) guardrails.
Preserve user edits. Run checks within the authorized scope.

Never merge, enable auto-merge, enter a merge queue or delegate merging.
Check for existing auto-merge and queue membership before starting and
before pushing. If active, pause for authorization to disable them.

## Steps

1. **Finish the change:** Create a branch if on the default branch. Make the
   smallest change that solves the goal.
2. **Prove it:** Verify every change directly (repro before/after, repo checks,
   or running the app for UI/runtime work). Delete temporary repro tests unless
   they clear the repo's testing bar.
3. **Open the PR:** Update the existing PR or open a ready PR against the verified base with a short problem/fix summary, a Verification note
   (`Tests kept: none` is fine), and any required repository details. Include screenshots only when authorized.
4. **Babysit to ready:** Once the PR is filed, use `watch_pull_request` in T3 Code or native PR monitoring elsewhere to monitor CI and review bots. Prove any
   fixes before pushing.
5. **Stop at the gate:** Confirm on live GitHub that the PR is open, up to date
   with the base branch, mergeable, not draft/`WIP:`, auto-merge is off,
   required checks are green, and review bots/human requests are resolved. Stop
   watching and hand off.

## Changes after review

Answer questions directly. If requested changes make the PR unready, use
the host's PR tools to mark the user's PR draft while fixing it. Verify the
new head before restoring readiness. Respect a request to stop immediately.

## Handoff and blockers

Report: PR link, head SHA, readiness state (ready / waiting on human approval /
blocked), proof, review outcome, risks, and explicit confirmation that the PR
is open, unmerged, and whether it is draft/WIP. If blocked (cannot prove,
ambiguous goal, obsolete PR, or out-of-scope action), stop watching and ask the
user with the available question tool or chat (recommendation first).
