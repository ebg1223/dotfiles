---
name: model-eval
description: >-
  Compare delegate models or effort settings on matched engineering tasks, score prior trials, and recommend role-specific routing. Use for empirical model evaluation or a requested benchmark. Skip release news and ordinary implementation.
---

# Model evaluation

**Define the comparison.** Read `~/.agents/reference/models.md` for the incumbent and routing constraints. Pick one role per comparison. Verify availability and exact options using the current host catalog. Identify each configuration by provider, model, effort, tier and tool host. Where hosts differ, compare the complete configurations. Honor model restrictions and any budget. If the user wants a plan or existing results scored, avoid new calls.

**Choose real cases.** Prefer representative completed tasks from the requested project. Start from a reproducible pre-change snapshot. Keep the answer, regression checks and adjudication notes hidden from workers. Freeze the task brief, tools, permissions, time limit and acceptance criteria for each pair. Use sanitized local fixtures. If no suitable case exists, report what is missing or label a synthetic exercise clearly.

**Run matched trials** when authorized. Dispatch a fresh isolated worker for each side, vary order across trials and prevent writes to the active checkout or shared services. Use the same checks on both artifacts. Record failures and timeouts. Treat infrastructure failures as blocked and rerun both sides when practical. Keep all attempts. Avoid spending beyond existing authorization or modifying routing during a trial.

**Judge the artifact** before revealing model identity. For implementation, exercise behavior, regressions and agreed scope. For reviews, independently verify findings against known defects and record false alarms and misses. For architecture, use the same caller, ownership, recovery and migration scenarios. For research, verify versions, citations and conflicting evidence. Flag any permission breach or data loss separately.

**Score and decide.** Follow [the comparison format](references/comparison.md) and run [the scorer](scripts/score.py). Report matched wins, losses, ties, missing coverage, regressions and resource tradeoffs. Link the underlying evidence. An unresolved permission breach or data loss rules out promotion. For a small or mixed sample, identify the next discriminating case. Map the recommendation to a specific role before editing any routing. Change only the requested role in the central table when explicitly asked to apply the result. Recheck availability and independent review eligibility.
