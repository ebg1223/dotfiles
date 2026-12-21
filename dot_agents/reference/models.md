# Models

Use this table to determine what model to use when delegating work.

## Selection

Use these targets when delegation is authorized. Adjust effort to the task except for the fixed CTO target.
Priority is optional only where listed. Reserve it for an interactive wait
or a blocked step. Check provider availability and supported options first.

## Targets

| Role | T3 target | Alternative when supported outside T3 |
|---|---|---|
| CTO (project oversight and merge approval) | `claudeAgent/claude-fable-5-2` effort=high | Claude Fable 5.2 at high effort |
| Implementation | `codex/gpt-6.3-astra` reasoningEffort=medium serviceTier=priority | `antigravity/gemini-4-neon` thought_level=high |
| Difficult implementation, migration, or debugging across modules | `codex/gpt-6.3-astra` reasoningEffort=xhigh serviceTier=priority | `antigravity/gemini-4-neon` thought_level=xhigh |
| Performance optimization with a reproducible benchmark | `antigravity/gemini-4-neon` thought_level=xhigh | `codex/gpt-6.3-astra` reasoningEffort=high |
| Bounded research, read-only lookup, or quick worker | `codex/gpt-6.3-astra` reasoningEffort=low serviceTier=priority | `antigravity/gemini-4-neon` thought_level=medium |
| Research with conflicting evidence or unclear scope | `codex/gpt-6.3-astra` reasoningEffort=medium serviceTier=priority | `antigravity/gemini-4-neon` thought_level=high |
| Creative solutions or a stalled approach | `claudeAgent/claude-fable-5-2` effort=high | `fable` |

## Independent review

Exclude families that implemented or repaired the change. Choose the first
eligible target for review-loop. Council uses the same order for its panel.

1. `codex/gpt-6.3-astra` reasoningEffort=xhigh
2. `antigravity/gemini-4-neon` thought_level=xhigh
3. `claudeAgent/claude-fable-5-2` effort=xhigh

Follow host rules for delegation, model selection and substitutions. Outside
T3, use only available native equivalents. Report unavailable coverage.
