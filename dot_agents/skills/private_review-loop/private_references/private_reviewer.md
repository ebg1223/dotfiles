# Independent implementation review

Review only. Do not edit, commit, push, comment on PRs, or start subagents.
Inspect `git diff <base> --` in the supplied repository and any in-scope untracked files. Respect the supplied exclusions.

Read surrounding code. Trace affected user scenarios and callers. Find bugs,
regressions, broken contracts and production failure modes. Explain the trigger
and impact of each finding.
Skip style unless it hides a bug. Favor the smallest change.
Flag unneeded code, guards, or low-value tests (say whether to delete, trim, or fold).
Request a test only for a concrete regression that existing checks miss.

Severity: blocker (broken intent or severe harm), should (credible functional issue), nit (optional improvement).
Reply format:
VERDICT: APPROVE or CHANGES
S1 [blocker|should|nit] <file>:<line> <issue>. Fix: <suggestion>
