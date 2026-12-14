# Living Plan: create and reconcile

Read this file when creating a new living plan or running a structural reconciliation pass. Routine status syncs need only `SKILL.md`.

## When to CREATE a new living plan

Create a plan when explicitly requested, when work will span sessions, or when multiple workstreams need persistent coordination. Reuse a relevant existing plan before creating another. Bounded work that can finish in one session needs no new plan unless one of these conditions applies.

1. **Assess first, write second.** Read the relevant planning docs, code, and git history. Delegate independent investigations only when the additional coverage warrants it. Verify their evidence. Do not invent status; cite evidence.
2. **Design the document around the task, not the template.** Before writing, decide: what is the ONE number/state the owner checks daily? What shape is the work (build arc, ops campaign, migration, research)? What vocabulary does this project actually speak? The document's sections, names, metrics, and pipeline steps must come from the task itself: a billing campaign tracks claims and dollars, a migration tracks cutover lanes and parity, a research effort tracks questions and evidence. A living plan that could describe any project describes none.
3. Copy the skeleton from `references/TEMPLATE.html` in this skill dir to the project. Canonical location: a `living-plans/` directory at the top level of the repo, named `living-plans/<job-name>.living-plan.html` (create the directory if missing). Only deviate if the project already keeps its living plan elsewhere (e.g. next to an established planning docs tree). Populate DATA, renaming, reshaping, and replacing sections per your design from step 2.
   Every plan carries an **embedded runbook**: a markdown block inside the same HTML file (`<script type="text/markdown" id="runbook">`, available to readers in the expandable Runbook section and excluded from `plan-data read`). If the project already has an established runbook, cite that instead of duplicating it.
   The division of labor:
   - **Plan (DATA)**: curated and scannable: status, milestones, decisions, next actions, plain-language narrative. Never raw logs.
   - **Runbook (embedded markdown)**: operational detail: exact commands and entrypoints, verification output, session notes, environment setup, rollback/recovery steps. Redact secrets and sensitive output. Append dated entries via `plan-data runbook-append` with a `##` heading.
   - The plan cites runbook entries (per-item refs like "runbook 2026-07-22"); facts flow runbook → distilled into plan; DATA never duplicates command detail.
4. Baseline DATA sections (a vocabulary, not a checklist; rename and reshape freely; omit what does not apply, keep the layered structure):
   - `meta`: title, one-line subtitle, `asOf` date, `sources`
   - `orientation`: the "Start Here" layer: `what`, `why`, `how` (pipeline steps as "VERB — explanation"), `principles` (standing rules/ground rules in force), `whereWeAre`, `glossary` (every piece of project lingo used anywhere else in the document)
   - `headline`: up to 6 stat cards (the numbers an owner checks daily)
   - `milestones`: the build arc with `status`, `pct`, `plain`, `details`
   - `tracks`: current workstreams with per-item status (the runbook layer)
   - `nextActions`: prioritized (1=next), each with a `ref` citation
   - `decisions`: `ruled` (settled, binding, with refs) vs `open` (blocking questions awaiting a human). This is the heart of the contract: agents MUST NOT act against a ruled decision or silently resolve an open one.
   - `phases`: execution history, grouped, collapsed by default
   - `updateLog`: dated changelog of the document itself
   - Task-specific sections: the domain timeline/metric table (dollars, claims, users, records migrated...), risk/contract registers, `codeMap`, environment inventories, whatever THIS task needs.
5. Statuses: `done | live | in_progress | designed | not_started | blocked | ruled | open`. Use them consistently; the template styles all of them. Add task-specific statuses if the domain has states these cannot express.
6. Link a plan into a plans server only when sharing it with that audience is authorized. Check for a name collision first.
7. Follow project policy and the user's branch permissions. Documentation follows the same approval rules as code.

## Reconciliation: keep the STRUCTURE alive too

Routine sync keeps the content true; reconciliation keeps the document itself fit for the project it now describes. Projects outgrow their plans: milestones complete and stop being the story, a side worklist becomes the main event, a section that once earned its space becomes noise.

Do a reconciliation pass when: a milestone/track completes or a new one starts; the user asks for an assessment, regroup, or "where are we"; priorities visibly reorganize; or routine syncs have started to feel like they are forcing updates into sections that no longer fit.

During reconciliation, restructuring is expected. Actively look for and make these improvements:

- **Promote / demote**: yesterday's headline metric that nobody checks anymore gives its card to today's; a track item that grew into the main effort becomes its own track or milestone; a completed arc collapses into a single history phase.
- **Reshape sections**: split a track whose items have diverged; merge sections that are saying the same thing; add a new task-specific section the project now needs; retire one that stopped earning its space (fold its facts into history; never silently drop them).
- **Rewrite the narrative**: `orientation.whereWeAre` and milestone `plain` text describe the CURRENT chapter, not the one where they were written. Re-read them as a newcomer would and rewrite what is stale. Prune glossary terms no longer used; add ones that crept in.
- **Re-baseline next actions**: rebuild the queue from current reality rather than patching the old list.

Rules that still hold during reconciliation: history is append-only (restructure the present, never rewrite the past); facts move, they do not disappear; renderer edits follow the "DATA shape is per-plan" mechanic; log the restructuring itself in `updateLog` ("reconciled: promoted X, merged Y/Z, retired W"). If the restructuring changes what the document claims the team is doing, confirm direction with the user first; reconciliation updates the contract, it must not unilaterally rewrite it.
