---
name: living-plan
description: >
  Create and maintain a living-plan HTML dashboard. Use when explicitly
  requested, when work spans sessions, or when it needs persistent
  coordination. Also use for explicit requests for a decision trail or append-only decision log.
  Update an existing plan when the task changes that plan's
  scope, decisions, status, dependencies, or verification evidence.
  Don't use for bounded single-session tasks unless requested.
metadata:
  short-description: "Create/maintain living-plan HTML dashboards"
---

# Living plan

## Decision history

For a decision log alone, follow [decision history](references/decision-history.md) and stop there. No dashboard is needed. For a plan, keep rulings in `decisions.ruled` and dated changes in `updateLog`. Link an existing trail when the chronology matters. Keep one authoritative record per decision.

## Dashboard

A living plan is ONE self-contained HTML file that serves four roles at once:

1. **The plan**: milestones, workstreams, dependencies, what "done" means
2. **The runbook/status**: what is live, what is blocked, exact next actions
3. **The onboarding doc**: a stranger reads top-down and understands the project in plain language, then drills into technical detail as needed
4. **The contract**: the agreed record between humans and agents: decisions ruled vs open, safety rules in force, and the current source of truth. If the plan and reality disagree, fix that immediately.

It is progressive-disclosure: headline stats → milestone bars → collapsible detail. Every claim cites its source (planning doc, PR, commit, run id).

For creating a new plan or running a structural reconciliation pass, read [references/create-and-reconcile.md](references/create-and-reconcile.md) first.

## Plan format

- Keep the plan in one standalone `const DATA = {...};` script. Use a JSON5 object. Comments, single quotes, unquoted keys and trailing commas work. Convert computed expressions and template strings to data first. The helper parses the object without executing code.
- Treat the runbook as visible to every reader. Remove credentials and private details from commands and output before storing them.
- Use the Node helper under this skill directory. It reads just the requested section and has its parser bundled alongside it.
  ```bash
  scripts/plan-data read  <plan.html>            # DATA object only → stdout (no runbook)
  scripts/plan-data write <plan.html> <data.js>  # replace DATA (or `-` = stdin)
  scripts/plan-data check <plan.html>            # parse-verify + list sections
  scripts/plan-data runbook <plan.html>          # embedded runbook markdown → stdout
  scripts/plan-data runbook-append <plan.html> <md|->  # append an entry to the runbook
  ```
  Read into a temporary file, edit it, then write it back. Each update validates the resulting DATA block before replacing the plan. The helper saves the previous file at `<plan.html>.bak`. Verify the update before removing that backup or making another edit.
- **DATA shape is per-plan, not fixed.** The template's sections are a starting vocabulary, not a schema. Add a small `if (has(DATA.x)) section(...)` renderer block only during plan creation or reconciliation, never during routine status sync, and keep the renderer content-free.
- The file must stay **fully self-contained**: no external JS/CSS/fonts/CDN. It must render from `file://`, a static server, or an email attachment.
- **Two-layer language everywhere.** Each milestone/track item carries:
  - `plain`: 2-4 sentences a newcomer understands: what it is, why it matters, what is actually left. No project lingo without explanation.
  - `details`: the precise technical record with citations (doc numbers, PRs, run ids, exact counts/dollars). Never delete facts to simplify; move them into `details`.
- **Append, don't erase history.** Completed phases stay (collapsed). Superseded plans get status changes, not deletion. `updateLog` gets a dated entry on EVERY edit, newest first.

## When to UPDATE an existing living plan (the sync loop)

Update the plan when the current task changes an effort it tracks: its scope, decisions, status, dependencies, or verification evidence. A plan directory or unrelated dashboard in the repository does not trigger an update. Routine sync changes content within the existing structure; if that structure no longer fits, read [references/create-and-reconcile.md](references/create-and-reconcile.md) and run reconciliation.

1. **Read before writing.** `plan-data read` the current DATA (never the whole file); understand what it claims.
2. Apply the delta, keeping both layers honest:
   - status/pct changes on affected milestones/tracks/items
   - update `plain` if the newcomer story changed; append to `details` with citations for what happened
   - move finished `nextActions` out; add newly unblocked ones
   - record any new user ruling under `decisions.ruled` (with date/ref); add newly surfaced questions under `decisions.open`
   - refresh `headline` numbers and `meta.asOf`
   - append an `updateLog` entry (date + one-line summary)
   - operational detail from the work (commands run, verification output, recovery notes) goes in the embedded runbook via `plan-data runbook-append`, cited from the plan, not into DATA
3. **Do not editorialize away bad news.** Blocked is blocked; failed runs are recorded. The document's value is that it is true.
4. Drift check while you are in there: if the document disagrees with reality anywhere, fix it and note it in `updateLog`.
5. Follow the project and user permissions for commits, pushes and publication.

## Orchestrating from a living plan (subagents)

The plan file is the orchestrator's source of truth for the whole job, not a handout. Never tell a subagent to "read the plan.html file": they burn context on the renderer and unrelated sections and may act outside their slice.

Instead, read DATA via `plan-data read` and:

- **Distill or excerpt**: paste only the relevant track items, ruled decisions, and next action with refs into the subagent brief.
- **Own the write-back**: subagents report results; the orchestrator applies them unless plan editing is the explicit delegated task.
- Always pass down relevant ruled decisions and `orientation.principles` directly in the brief.

## Verification

`plan-data write` and `runbook-append` validate DATA before saving and exit with an error on failure, so a successful run needs no separate check. After creating a plan or editing the HTML directly, run:

```bash
<skill-dir>/scripts/plan-data check <plan.html>
```

Also sanity-check that every glossary-worthy term you introduced in `plain` text is either self-explanatory or in `orientation.glossary`.

## Style rules

- **Tailored beats generic, everywhere.** Milestone names, headline cards, pipeline verbs, captions, and statuses should speak the project's exact language.
- Plain layer: short sentences, no acronym without expansion, explain *why it matters*, name dollar/count stakes when real.
- Technical layer: exact numbers, ids, and citations for audit reconstruction.
- Keep the top-level scan view stable and small; growth goes inside collapsed `details`/`plain` panels.
- Light mode, no external deps, no build step. One-line section captions under each heading.
