---
name: work
description: >-
  Engineering workflows for features, debugging and PRs. Use for /work or when AGENTS.md calls for it.
---

# Work

Own the outcome and its verification. Keep a short checklist of unfinished outcomes on substantial tasks. After an interruption, check current state and resume from the latest decisions.

## Choose the workflow

- For changed behavior, use [feature](playbooks/feature.md). For a known symptom, use [bug fix](playbooks/bug-fix.md).
- For an unresolved design tradeoff about ownership, contracts, concurrency, migration or recovery, use `architect`. Follow established patterns directly when the choice is clear.
- For a review alone, inspect the actual diff, checks and behavior. Report findings with evidence in chat. Leave the code and PR unchanged.
- For a requested PR, use [opening a PR](playbooks/opening-a-pr.md). For authorized PR repairs or merge readiness, use `review-loop`. Apply only the steps within scope.
- Keep decisions in the existing PR, plan or handoff. Use the decision log in `living-plan` if a separate chronology is needed. Consult [engineering principles](references/principles.md) for specific tradeoffs as needed.

If a call fails, identify the cause. Respect denials, try permitted alternatives and keep working on independent steps. Report the specific blocker if no authorized path remains.

## When delegating

Use the shared model table. On T3, read [dispatch conventions](references/t3-dispatch.md) before the first dispatch. Plain Claude Code uses `Agent` with `subagent_type: "delegate"` and an explicit model. Standalone Antigravity uses `invoke_subagent`.

Give each worker the outcome, relevant decisions, inputs, dependencies, owned paths, limits on edits and verification to return. Include the base commit for repository changes. Keep reviewers read-only. Isolate simultaneous writers and assign each file to one owner. Pass only the rules the worker needs.
