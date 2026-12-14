#!/usr/bin/env python3
"""Read-only checks for a shared agent directory. Never load code from the audited tree."""
import argparse
import json
import re
import sys
from collections import defaultdict
from pathlib import Path
from urllib.parse import unquote

try:
    import yaml
except ImportError:
    print("PyYAML is needed. Try /usr/bin/python3 -B on Linux.", file=sys.stderr)
    sys.exit(2)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--home", type=Path, default=Path.home())
    parser.add_argument("--root", type=Path)
    parser.add_argument("--skip-links", action="store_true")
    parser.add_argument("--catalog", help="T3 structured capability JSON file, or - for stdin")
    args = parser.parse_args()
    home = args.home.expanduser()
    root = (args.root or home / ".agents").expanduser().resolve()
    if not (root / "skills").is_dir():
        parser.error(f"No skills directory in {root}")
    counts = defaultdict(int)

    def report(file, line, message, level="ERROR"):
        counts[level] += 1
        print(f"{level} {file}:{line} {message}")

    def lines(file):
        if not file.is_file():
            report(file, 1, "Missing file")
            return []
        return file.read_text().splitlines()

    def metadata(file, header=False):
        text = lines(file)
        offset = 0
        if header:
            if not text or text[0] != "---" or "---" not in text[1:]:
                report(file, 1, "Missing YAML header or terminator")
                return {}
            offset = 1
            text = text[1:text.index("---", 1)]
        try:
            obj = yaml.safe_load("\n".join(text))
        except yaml.YAMLError as exc:
            mark = getattr(exc, "problem_mark", None)
            report(file, offset + 1 + (mark.line if mark else 0), "Invalid YAML")
            return {}
        if not isinstance(obj, dict):
            report(file, 1, "Expected mapping")
            return {}
        return obj

    skills = {}
    manual = set()
    for folder in sorted((root / "skills").iterdir()):
        if folder.name.startswith(".") or not (folder.is_dir() or folder.is_symlink()):
            continue
        file = folder / "SKILL.md"
        info = metadata(file, True)
        if info.get("name") != folder.name or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", folder.name):
            report(file, 2, "Skill name must match the directory")
        if not isinstance(info.get("description"), str) or not info["description"].strip():
            report(file, 3, "Missing description")
        skills[folder.name] = folder
        ui = folder / "agents/openai.yaml"
        policy = metadata(ui).get("policy", {}) if ui.exists() else {}
        if not isinstance(policy, dict):
            report(ui, 1, "Invalid invocation policy")
            continue
        implicit = policy.get("allow_implicit_invocation", True)
        explicit = info.get("disable-model-invocation", False)
        if type(implicit) is not bool or type(explicit) is not bool:
            report(file, 1, "Invocation flags must be booleans")
        elif implicit == explicit:
            report(file, 1, "Claude and Codex invocation controls differ", "WARN")
        elif explicit:
            manual.add(folder.name)
    if not skills:
        report(root / "skills", 1, "No skills found")
    lock = root / ".skill-lock.json"
    if lock.exists():
        entries = json.loads(lock.read_text())["skills"]
        for name in sorted(set(entries) - skills.keys()):
            report(lock, 1, f"Installer entry without local skill: {name}", "WARN")

    global_file = root / "AGENTS.md"
    lines(global_file)
    if not args.skip_links:
        links = {}
        for host in (".codex", ".claude", ".gemini", ".gemini/config", ".config/opencode"):
            if (home / host).is_dir():
                links[home / host / "AGENTS.md"] = global_file
        if (home / ".claude").is_dir():
            links[home / ".claude/CLAUDE.md"] = global_file
            for delegate in (root / "agents").glob("*.md"):
                links[home / ".claude/agents" / delegate.name] = delegate
        for host in (".claude", ".gemini/config"):
            if not (home / host).is_dir():
                continue
            path = home / host / "skills"
            for name, folder in skills.items():
                if host == ".gemini/config" and name == "answer-me-with-html":
                    continue
                links[path / name] = folder
            for item in path.glob("*"):
                if item.is_symlink() and not item.exists() and item not in links:
                    report(item, 1, "Dangling skill link")
        for link, target in links.items():
            if not link.exists() or not target.exists() or not link.samefile(target):
                report(link, 1, f"Expected shared target {target}")
        print(f"Host paths checked: {len(links)}")
    else:
        print("Host links skipped")

    table = root / "reference/models.md"
    table_lines = lines(table)
    targets = []
    for n, line in enumerate(table_lines, 1):
        if line.startswith("|"):
            for model, options in re.findall(r"`([\w.-]+/[^\s`]+)`((?: \w+=[\w.-]+)*)", line):
                targets.append((n, model, options.split()))
    if not targets:
        report(table, 1, "No configured T3 targets")
    if args.catalog:
        obj = json.load(sys.stdin) if args.catalog == "-" else json.loads(Path(args.catalog).read_text())
        providers = {p["providerInstanceId"]: p for p in obj["providers"]}
        for n, target, settings in targets:
            provider, model = target.split("/", 1)
            p = providers.get(provider)
            if not p:
                report(table, n, f"Provider absent from catalog: {provider}", "WARN")
                continue
            if p.get("canRunChildTask") is False:
                report(table, n, f"Provider disabled: {provider}")
            entry = next((m for m in p.get("models", []) if m["id"] == model), None)
            if not entry:
                report(table, n, f"Target absent from catalog: {target}",
                       "WARN" if p.get("omittedModels") else "ERROR")
                continue
            if settings and entry.get("options") is None:
                report(table, n, f"Options unavailable for {target}", "WARN")
                continue
            allowed = {o["id"]: o["values"] for o in entry.get("options") or []}
            for setting in settings:
                key, value = setting.split("=", 1)
                if value not in [str(v).lower() if isinstance(v, bool) else str(v) for v in allowed.get(key, [])]:
                    report(table, n, f"Unsupported {target} setting: {setting}")
    else:
        print("Provider availability and options unchecked. Supply --catalog to compare.")

    seen = {}
    configured = {model for _, model, _ in targets}
    docs = [global_file, table, *sorted((root / "agents").glob("*.md"))]
    for folder in skills.values():
        docs.extend(sorted(folder.rglob("*.md")))
    for file in docs:
        if not file.is_file():
            continue
        fence = None
        for n, line in enumerate(lines(file), 1):
            marker = re.match(r"^\s*(`{3,}|~{3,})", line)
            if marker:
                if not fence:
                    fence = marker[1]
                elif line.strip().startswith(fence) and not line.strip().strip(fence[0]):
                    fence = None
                continue
            if fence or line.startswith("    "):
                continue
            prose = re.sub(r"(`+).*?\1", "", line)
            for ref in re.findall(r"\]\(([^)\s]+)\)", prose):
                if re.match(r"(?:[a-zA-Z][\w+.-]*:|#|//|<)", ref):
                    continue
                path = unquote(ref.split("#")[0])
                dest = (home / path[2:]) if path.startswith("~/") else file.parent / path
                if not dest.exists():
                    report(file, n, f"Missing link: {path}")
            for name in re.findall(r"~/\.agents/skills/([\w-]+)", line):
                if name not in skills:
                    report(file, n, f"Unknown skill directory: {name}")
            if file != table:
                for model in re.findall(r"`((?:codex|claudeAgent|antigravity|grok|opencode|pi)/[\w./-]+)`", line):
                    report(file, n, ("Repeated" if model in configured else "Unlisted") + f" model target: {model}", "WARN")
            key = " ".join(re.sub(r"^\s*(?:[-*]|\d+\.)\s+", "", line).split()).casefold()
            if len(key) >= 90:
                if key in seen and seen[key][0] != file:
                    other, num = seen[key]
                    report(file, n, f"Repeated instruction from {other}:{num}", "WARN")
                else:
                    seen[key] = (file, n)
    print(f"{len(skills)} skills, {len(manual)} manual, {len(targets)} T3 assignments, "
          f"{counts['ERROR']} errors, {counts['WARN']} warnings")
    return int(counts["ERROR"] > 0)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, TypeError, KeyError, AttributeError, OSError, RuntimeError) as error:
        print(f"Invalid input: {error}", file=sys.stderr)
        sys.exit(2)
