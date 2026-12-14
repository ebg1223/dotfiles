# Engineering tradeoffs

Use the relevant section when choosing between solutions.

## Scope

Start with the simplest change that serves real callers. Keep compatibility for consumers still in use. Before removing an old path, check migration order and rollback. Turn recurring mistakes into a type, test or automated check when practical.

## State

Give each fact one authoritative owner. Derive redundant values. Validate external input at the boundary. For retries, sync and migration, define what happens after partial completion, duplicate delivery and a restart.

## Verification

Check assumptions about callers against actual usage. Prove a complete path before applying a pattern widely. Exercise behavior through the public interface. Use tests that distinguish the old failure from the intended outcome. Automate repeated checks when doing so makes the next run safer or easier to reproduce.
