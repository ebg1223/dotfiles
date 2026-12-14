#!/bin/sh
# Injects the post-compaction resume note after compaction.
# Registered in ~/.claude/settings.json under hooks.SessionStart (matcher: compact).
# Touch ~/.agents/hooks/off to silence it.
set -eu
dir=$(dirname "$0")
[ -f "$dir/off" ] && exit 0
cat "$dir/session-start-context.md"
