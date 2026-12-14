#!/usr/bin/env bash
set -euo pipefail
skill=$(cd "$(dirname "$0")/../dot_agents/skills/living-plan" && pwd)
tool="$skill/scripts/executable_plan-data"
plan_data() { node "$tool" "$@"; }
temp=$(mktemp -d)
trap 'rm -rf "$temp"' EXIT
cd "$temp"

cp "$skill/references/TEMPLATE.html" plan.html
plan_data check plan.html >/dev/null
plan_data read plan.html > original.js
plan_data write plan.html original.js >/dev/null
cmp plan.html "$skill/references/TEMPLATE.html"
cmp plan.html.bak plan.html
plan_data read plan.html | cmp - original.js

printf '%s\n' 'first </script> and </ScRiPt> with ü' > runbook.md
plan_data runbook-append plan.html runbook.md >/dev/null
plan_data runbook plan.html | cmp - runbook.md
cp plan.html before.html
ln -s plan.html link.html
printf '%s\n' '{updateLog:["compact"], order: 2, nested: {a:true,},}' > compact.js
plan_data write link.html compact.js >/dev/null
[[ -L link.html ]]
cmp link.html.bak before.html
plan_data check plan.html >/dev/null
plan_data read plan.html | cmp - compact.js
plan_data runbook plan.html | cmp - runbook.md
plan_data write plan.html - < original.js >/dev/null
cmp plan.html before.html
printf '\nnext\n' | plan_data runbook-append plan.html - >/dev/null
cmp plan.html.bak before.html
plan_data read plan.html | cmp - original.js
plan_data runbook plan.html | grep -qx next

cp plan.html unchanged.html
for input in '[]' '{broken' '{invalid: unknown}' '{title:"</ScRiPt>"}' '{marker:process.exit(0)}'; do
  if printf '%s\n' "$input" | plan_data write plan.html - >/dev/null 2>&1; then
    echo 'invalid DATA accepted' >&2
    exit 1
  fi
  cmp unchanged.html plan.html
  cmp before.html plan.html.bak
done
printf '<script>const DATA = {check:process.exit(0)};</script>\n' > invalid.html
if plan_data check invalid.html >/dev/null 2>&1; then exit 1; fi
printf '<html><body><script>\r\n const DATA = {updateLog:[1]};\r\n</script></body></html>' > compact.html
plan_data check compact.html >/dev/null
printf '%s' 'hello' | plan_data runbook-append compact.html - >/dev/null
plan_data runbook compact.html | grep -qx hello
printf '%s' '{updateLog:[2]};' | plan_data write compact.html - >/dev/null
plan_data read compact.html | grep -Fqx '{updateLog:[2]}'
printf '%s\n' 'PASS living-plan template, compact and multiline DATA, CRLF, runbook, symlinks, backups, invalid inputs'
