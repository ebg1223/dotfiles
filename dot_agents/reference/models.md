# Models

The delegate model table for `work`, `architect`, `review-loop`, and project skills. Change model targets here. Use only `codex/gpt-6.3-astra` for GPT delegates.

## Role selection

Use the most specific role. The Next.js and performance rows take precedence over general implementation rows. A detailed plan names the files, constraints, and acceptance checks. If the worker must discover the design, use the cross-cutting or difficult implementation row.

## Independent review

1. Identify every model family that contributed code to this change, including repairs. Use the review rows for those families in table order. Exclude all authors. Changing model or session within one family does not make it independent.
2. Pick one fresh reviewer per round. Try the primary column first. If the authors occupy all applicable primary slots, promote the first eligible additional reviewer. For GPT and Claude coauthors, that is Gemini.
3. Only a verified critical issue in round 1 warrants one additional reviewer. Follow `review-loop` for timing. Exclude the current primary reviewer and all authors. Prefer the additional column, then any remaining eligible primary.
4. Respect host availability and substitution rules. If no eligible family is available, report the missing coverage and continue the parent's review. Keep the independent gate open.

## Targets

| Role | T3 target | Additional reviewer after a critical finding | Plain Claude Code |
|---|---|---|---|
| Implementation with a detailed plan | `codex/gpt-6.3-astra` reasoningEffort=high serviceTier=priority | | `opus`, effort medium |
| Cross-cutting implementation, concurrent changes, or coordination | `claudeAgent/claude-opus-5-5` effort=high | | `opus`, effort high |
| Difficult implementation, migration, or debugging across modules | `codex/gpt-6.3-astra` reasoningEffort=xhigh serviceTier=priority | | `opus`, effort xhigh |
| Full Next.js app with a high cost of a failed first attempt | `claudeAgent/claude-fable-5-2` effort=high | | `fable`, effort high |
| Performance optimization with a reproducible benchmark | `antigravity/gemini-4-neon` thought_level=high | | `opus`, effort high |
| Bounded research, read-only lookup, or quick worker | `codex/gpt-6.3-astra` reasoningEffort=high serviceTier=priority | | `opus` |
| Research with conflicting evidence or unclear scope | `codex/gpt-6.3-astra` reasoningEffort=high serviceTier=priority | | `opus`, effort high |
| Review of GPT code | `claudeAgent/claude-opus-5-5` effort=xhigh | `antigravity/gemini-4-neon` thought_level=xhigh | `opus` |
| Review of Claude code | `codex/gpt-6.3-astra` reasoningEffort=xhigh serviceTier=priority | `antigravity/gemini-4-neon` thought_level=xhigh | Requires a non-Claude reviewer |
| Review of Gemini code | `claudeAgent/claude-opus-5-5` effort=xhigh | `codex/gpt-6.3-astra` reasoningEffort=xhigh serviceTier=priority | `opus` |
| Architect candidates | One `claudeAgent/claude-fable-5-2` effort=high and one `codex/gpt-6.3-astra` reasoningEffort=xhigh serviceTier=priority | | `fable` plus a non-Claude candidate |
| Independent live tester | `codex/gpt-6.3-astra` reasoningEffort=high for Claude or Gemini work. Use `antigravity/gemini-4-neon` thought_level=high for GPT work | | A fresh delegate from another family when available |
| Creative solutions or a stalled approach | `claudeAgent/claude-fable-5-2` effort=high | | `fable` |

Give the tester the user-visible acceptance checks and access to the running artifact. Verify tool access before dispatch. If several families wrote the code, choose a tester from an unused family with the required tools. The parent checks review findings and sends only confirmed defects to the implementer. If a fix expands the agreed scope, reassess it before continuing.
