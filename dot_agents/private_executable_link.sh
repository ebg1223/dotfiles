#!/bin/sh
# Add missing links. Never replace files or redirect existing links.
set -eu
A="$HOME/.agents"
fail=0
link() {
  if [ ! -e "$1" ]; then
    echo "MISSING $1"; fail=1
  elif [ -L "$2" ]; then
    if ! [ "$1" -ef "$2" ]; then
      echo "DRIFT $2 -> $(readlink "$2") (expected $1)"; fail=1
    fi
  elif [ -e "$2" ]; then
    echo "BLOCKED $2"; fail=1
  else
    mkdir -p "$(dirname "$2")"
    ln -s "$1" "$2"
    echo "linked $2 -> $1"
  fi
}
for file in .claude/CLAUDE.md .claude/AGENTS.md .codex/AGENTS.md .grok/AGENTS.md \
            .config/opencode/AGENTS.md .gemini/AGENTS.md .gemini/config/AGENTS.md \
            .gemini/GEMINI.md .gemini/config/GEMINI.md; do
  link "$A/AGENTS.md" "$HOME/$file"
done
for d in "$A"/skills/*; do
  [ -f "$d/SKILL.md" ] || continue
  n=${d##*/}
  link "$d" "$HOME/.claude/skills/$n"
  [ "$n" = answer-me-with-html ] || link "$d" "$HOME/.gemini/config/skills/$n"
done
for f in "$A"/agents/*.md; do
  [ -f "$f" ] || continue
  link "$f" "$HOME/.claude/agents/${f##*/}"
done
for l in "$HOME"/.claude/skills/* "$HOME"/.claude/agents/* "$HOME"/.gemini/config/skills/*; do
  if [ -L "$l" ] && [ ! -e "$l" ]; then
    echo "DANGLING $l -> $(readlink "$l")"; fail=1
  fi
done
python3 - <<'PY' || fail=1
import json
from pathlib import Path
home = Path.home()
root = home / ".agents"
hook = root / "hooks/session-start.sh"
settings = json.loads((home / ".claude/settings.json").read_text())
groups = settings.get("hooks", {}).get("SessionStart", [])
if not any(item.get("type") == "command" and item.get("command") == str(hook)
           for group in groups if group.get("matcher") == "compact"
           for item in group.get("hooks", [])):
    raise SystemExit("Missing compact SessionStart command in Claude settings")
config = home / ".gemini/config/skills.json"
entry = {"path": str(root / "skills"), "exclude": ["answer-me-with-html"]}
if not config.exists() and not config.is_symlink():
    with config.open("x") as f:
        print(json.dumps({"entries": [entry]}, indent=2), file=f)
entries = json.loads(config.read_text()).get("entries", [])
matches = [e for e in entries if e.get("path") == entry["path"]]
if len(matches) != 1 or matches[0].get("exclude") != entry["exclude"]:
    raise SystemExit(f"Check shared skills path and exclusions in {config}")
PY
[ -x "$A/hooks/session-start.sh" ] && [ -r "$A/hooks/session-start-context.md" ] || fail=1
[ "$fail" = 0 ] && echo "ok: all links match"
exit "$fail"
