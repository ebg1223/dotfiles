---
name: council
description: Use when the user explicitly asks for a council review or council score.
---

# Council

Default to a single read-only round. When repairs are authorized, address
known issues and outstanding feedback first. Run relevant checks.

Run three fresh read-only delegates in parallel using the [model priority](../../reference/models.md).
Use distinct eligible families first. Reuse an eligible family in a fresh
session if needed and report the mix. Respect host limits and report gaps.

For code reviews or `council N`, ask each delegate for a score out of 10. Tell
them to flag low-value or redundant tests and not deduct points for missing
permanent tests on narrow fixes or UI polish when proof is provided.

## Running rounds

- Verify each delegate's findings against the code as results arrive, but do
  not edit files until all delegates finish the round.
- For authorized repairs, fix confirmed bugs and repeat for up to three rounds.
  Stop early at the requested score or when no actionable findings remain.
  Report any unmet target.
- Fight scope creep: never add tests or helpers just to chase nits or higher
  scores. If the PR size starts to grow meaningfully from review changes, stop
  immediately and check with the user.

## Reporting

Report all results in the thread. Only when updating the user's PR is in scope, include a table like this in its description using the actual model names:

```markdown
## Council review

Rounds: 2

| Delegate | Round 1 | Round 2 |
| --- | --- | --- |
| Reviewer A | 7/10 | 9/10 |
| Reviewer B | 8/10 | 10/10 |
| Reviewer C | 7/10 | 9/10 |
```

Write `no score` if a delegate omits one; never invent a score.
