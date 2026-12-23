"""Exercise cleanup in a disposable home directory."""
import argparse
import os
from pathlib import Path
import runpy
import subprocess
import tempfile
import time
from unittest.mock import patch

script = Path(__file__).resolve().parents[1] / "private_dot_local/bin/executable_build-cleanup"
run = runpy.run_path(str(script))["run"]
with tempfile.TemporaryDirectory() as tmp:
    home = Path(tmp).resolve()
    state = home / "state"
    state.mkdir()
    source = home / "src/whhc-ios-builds/abcdef123-test"
    source.mkdir(parents=True)
    for name in ("bun.lock", "package.json"):
        (source / name).touch()
    modules = source / "node_modules"
    modules.mkdir()
    old = time.time() - 9 * 86400
    def age(path):
        os.utime(path, (old, old))

    linked = source / "apps/a/node_modules"
    linked.parent.mkdir(parents=True)
    outside = home / "outside"
    outside.mkdir()
    age(outside)
    linked.symlink_to(outside)
    tracked = source / "packages/example/node_modules/test.txt"
    tracked.parent.mkdir(parents=True)
    tracked.touch()
    subprocess.run(["git", "init", "-q", str(source)], check=True)
    subprocess.run(["git", "-C", source, "add", "-f", tracked], check=True)
    age(tracked)
    age(tracked.parent)
    fresh = modules / "fresh"
    fresh.touch()
    age(modules)
    status = {"daemon":{"health":"running"}, "leases":[1], "waiting":[], "installs":[],
              "queueDepth":0, "physicalQueueDepth":0, "capacity":{"global":{"reserved":0}}}
    real = run.__globals__["output"]
    def output(*cmd):
        import json
        if cmd[0] == "simlock":
            return json.dumps(status)
        if cmd[0] in ("ps", "lsof"):
            return ""
        return real(*cmd)

    args = argparse.Namespace(dry_run=False, scheduled=False)
    with patch.dict(run.__globals__, HOME=home, STATE=state, output=output, prune=lambda dry: None):
        run(args)
        assert not (state / "nightly").exists()
        status["leases"] = []
        run(args)
        assert fresh.exists()
        age(fresh)
        args.dry_run = True
        run(args)
        assert fresh.exists()
        args.dry_run = False
        run(args)
        assert not modules.exists()
        assert linked.is_symlink() and outside.exists() and tracked.exists()
        assert (source / "bun.lock").exists()
print("Cleanup checks passed")
