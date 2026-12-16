# Shared agent setup

AGENTS.md defines preferences and permissions. Skills inherit them. A workflow
name alone cannot authorize merging, rewriting shared branches or contacting
someone else. Use catch-up for a recap, modernize for an existing PR, full-stop
for a ready PR and full-send for delivery with explicit merge approval.
Review-loop uses one independent reviewer and council requests a panel.
See [model selection](reference/models.md).

Chezmoi installs the shared instructions, model reference, Claude compaction
hook, linker, installer lockfile and locally maintained skills. Codex discovers
skills here directly. Claude reads symlinks. After applying chezmoi or changing
skills, run `~/.agents/link.sh` with Python 3 installed. It also links Grok,
OpenCode and Gemini instructions and sets up Gemini skill discovery, excluding
answer-me-with-html. Existing files and incorrect links are reported for review.
Remove obsolete symlinks only after verifying their targets.

Keep local edits to grilling when updating installer skills. The lockfile
records installer provenance. Restore other downloaded skills separately.
Touch `hooks/off` to silence the Claude compaction note.
