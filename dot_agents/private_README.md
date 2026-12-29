# Shared agent setup

AGENTS.md defines preferences and permissions. Skills inherit them. A workflow
name alone cannot authorize merging, rewriting shared branches or contacting
someone else. Use catch-up for a recap, modernize for an existing PR and
project-manager to coordinate work through delivery.
Review-loop uses one independent reviewer and council requests a panel.
The user names the models for reviews and panels. Only astra-opus-team presets
models: GPT-6.3 Astra in Persistent Mode leads Claude Opus 5.6 subagents.

Chezmoi installs the shared instructions, Claude compaction
hook, linker, installer lockfile and locally maintained skills. Codex discovers
skills here directly. Claude reads symlinks. After applying chezmoi or changing
skills, run `~/.agents/link.sh` with Python 3 installed. It also links Grok,
OpenCode and Gemini instructions and sets up Gemini skill discovery, excluding
answer-me-with-html. Existing files and incorrect links are reported for review.
Remove obsolete symlinks only after verifying their targets.

Grilling, wait-what, wizard and answer-me-with-html all have local edits that an
installer update can overwrite. Back up and compare them before updating, then
reapply the edits. Chezmoi tracks only grilling. The lockfile records installer
provenance.
Touch `hooks/off` to silence the Claude compaction note.
