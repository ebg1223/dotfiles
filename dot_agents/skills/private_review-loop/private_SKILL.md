---
name: review-loop
description: Use when the developer requests a review loop or Project Manager selects an implementation for production-readiness review.
---

# Review Loop

Assess whether the implementation is ready for production. Keep strategic questions about project direction with the CTO.

Use the model the developer named for a fresh independent reviewer. If they
named none, ask once before the first round. A plain review is read-only. Apply repairs only within authorized scope.

Make the smallest changes that resolve verified findings. Push back on scope
creep. If the PR size starts to grow meaningfully from review changes, stop
immediately.

## Budget

- Up to 3 rounds (up to 5 for security, auth, permissions, data loss, or
  concurrency, or if the user asks).
- Stop early if a round only has nits, or if your edits are only docs,
  comments, formatting, or deleting redundant tests.

## 1. Prepare the review

From the checkout, run [scope.py](scripts/scope.py) once with the actual PR base branch.

```sh
python3 ~/.agents/skills/review-loop/scripts/scope.py --branch <branch>
```

Use `--worktree` for uncommitted work alone or `--base <ref>` for an available local base. Keep unrelated changes out of scope. Clarify inseparable edits. Run relevant checks.

Send the reviewer the absolute path to the [standing brief](references/reviewer.md), repo, base SHA, intended behavior, user scenarios, exclusions, in-scope untracked files and check results including gaps. Inline the brief if the reviewer cannot access it.

## 2. Handle findings

Verify each finding against the changed behavior. Weigh likelihood and
impact. A rare data-loss path or permission bypass can still block release.
Treat unsupported test requests as nits.

- **Agree:** Make the smallest fix (prefer deleting or narrowing code over
  adding helpers, caches, or options) and prove it works. Keep a permanent test
  only if it clears the repo's testing bar.
- **Disagree:** Reply with concrete evidence (`file:line`, test, or output).
- **Nit or out of scope:** Decline in one line and note it as a follow-up.

Re-run checks and the helper with `--base <original-base-sha>`. If the PR grew meaningfully
from review changes, stop immediately and check with the user before doing more.

## 3. Follow-up rounds

Run another round only if a blocker or `should` is still open, or if behavior
code changed after the last review.

Send a fresh review task with the original
brief, what you fixed or disputed (with evidence), and the diff since the last
round. Ask the reviewer to check only open findings and changed code, and mark
each old ID as `resolved` or `still open: <reason>`.

## 4. Finish

- **Approved:** No open blockers or `should` items on the current diff.
- **Stuck or out of rounds:** Summarize both sides in 2-3 lines each and let
  the user decide. Hitting the round limit is not approval.

Do not push during the loop. After approval, return control to Project Manager for authorized delivery. For a standalone review, push only if asked. When updating the user's PR after approval, add to its description:

`Reviewed with review-loop: <N> rounds with <model display name>. Verdict: approved.`

Summarize: rounds, model used, diff size before/after, what changed, declined
findings, and whether you pushed.
