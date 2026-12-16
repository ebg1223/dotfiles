---
name: full-send
description: Use when the user explicitly requests the full send PR workflow. Merge requires confirmation.
---

# Full Send

Prepare and verify the PR, then merge when authorized.
Only assume this autonomy when the user explicitly says "full send".

## Permissions

Follow AGENTS.md and the host's tool rules throughout. Verify the PR owner,
default branch and local changes first. Work on the user's task branch.
For a rebase, follow the [modernize](../modernize/SKILL.md) guardrails.
Preserve user edits. Run checks within the authorized scope.

Merge only with explicit confirmation for this PR. The phrase "full send"
alone does not grant that permission. If needed, ask once at the merge gate
and leave the PR ready while awaiting the answer.

## Steps

1. **Finish the change:** Create a branch if on the default branch. Make the
   smallest change that solves the goal.
2. **Prove it:** Verify every change directly (repro before/after, repo checks,
   or running the app for UI/runtime work). Delete temporary repro tests unless
   they clear the repo's testing bar.
3. **Open the PR:** Update the existing PR or open a ready PR against the verified base with a short problem/fix summary, a Verification note
   (`Tests kept: none` is fine), and any required repository details. Include screenshots only when authorized.
4. **Babysit to green:** Once the PR is filed, use `watch_pull_request` in T3 Code or native PR monitoring elsewhere to stay active through CI and review bots.
   Prove any fixes before pushing.
5. **Merge:** When the merge gate passes and the user has authorized this merge, merge via the repo's normal method
   (never `--admin`). If a merge queue or auto-merge is used, wait until GitHub
   shows the PR as merged.
6. **Report:** Share the PR link, merge commit, proof, and decisions made.

## Merge gate

All true on the latest commit, with no outstanding required approvals or unresolved blocking reviews:

- Proof covers every change in the diff.
- Required checks are green and review bots finished with each finding fixed or addressed with evidence.
- No human review still requests changes.
- Branch is up to date with the default branch and mergeable (`BEHIND` or
  `DIRTY` means rebase and re-verify).

## Asking the user

If blocked (cannot prove the change, merge gate cannot pass, ambiguous goal,
obsolete PR, or out-of-scope action like prod/data deletion), stop watching the
PR and use the available question tool or chat with the PR link, blocker, and options
(recommendation first). Decide everything else yourself and list those calls in
the final report.
