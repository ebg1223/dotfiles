#!/usr/bin/env python3
"""Print a review scope from the repository root without changing the checkout."""
import argparse
import os
import subprocess
import sys


def git(*args):
    result = subprocess.run(["git", *args], stdout=subprocess.PIPE, text=True)
    if result.returncode:
        sys.exit(result.returncode)
    return result.stdout.rstrip("\n")


parser = argparse.ArgumentParser(description=__doc__)
mode = parser.add_mutually_exclusive_group(required=True)
mode.add_argument("--branch", help="fetch a PR base branch from origin")
mode.add_argument("--base", help="local base ref or previously reported base SHA")
mode.add_argument("--worktree", action="store_true", help="uncommitted changes only")
args = parser.parse_args()

root = git("rev-parse", "--show-toplevel")
os.chdir(root)
head = git("rev-parse", "--verify", "HEAD")
if args.branch is not None:
    ref = "refs/heads/" + args.branch
    git("check-ref-format", ref)
    git("fetch", "--no-tags", "origin", ref)
    target = git("rev-parse", "--verify", "FETCH_HEAD")
elif args.base is not None:
    target = git("rev-parse", "--verify", "--end-of-options", args.base + "^{commit}")
else:
    target = head
base = git("merge-base", head, target)
status = git("status", "--short", "--untracked-files=all")
files = git("diff", "--name-status", base, "--")
size = git("diff", "--shortstat", base, "--").strip()
print(f"Repo: {root}\nHEAD: {head}\nBase: {base}")
print(f"Tracked diff: {size or 'empty'}\n{files}" if files else "Tracked diff: empty")
print("Working tree (?? untracked, excluded from diff):")
print(status or "clean")
