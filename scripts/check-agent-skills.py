"""Run with Python 3 and PyYAML against a rendered agent setup, using isolated fixtures."""
import json
import os
import re
import shutil

import yaml
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(sys.argv.pop(1)).resolve() if len(sys.argv) > 1 else Path.home() / ".agents"
SKILLS = ROOT / "skills"


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.d = Path(scratch.name).resolve()

    def test_skills(self):
        entries = list(SKILLS.glob("*/SKILL.md"))
        self.assertTrue(entries)
        for entry in entries:
            with self.subTest(entry=entry):
                header, body = entry.read_text().split("---", 2)[1:]
                meta = yaml.safe_load(header)
                self.assertEqual(meta["name"], entry.parent.name)
                self.assertTrue(meta["description"].strip())
                interface = entry.parent / "agents/openai.yaml"
                if interface.exists():
                    self.assertTrue(yaml.safe_load(interface.read_text())["interface"]["display_name"])
                for link in re.findall(r"\]\(([^)# :]+)\)", body):
                    self.assertTrue((entry.parent / link).exists(), link)

    def test_links(self):
        root = self.d / ".agents"
        shutil.copytree(ROOT / "hooks", root / "hooks")
        (root / "AGENTS.md").touch()
        for name in ("demo", "answer-me-with-html"):
            skill = root / "skills" / name
            skill.mkdir(parents=True)
            (skill / "SKILL.md").touch()
        claude = self.d / ".claude"
        claude.mkdir()
        hook = dict(type="command", command=str(root / "hooks/session-start.sh"))
        group = dict(matcher="compact", hooks=[hook])
        settings = claude / "settings.json"
        settings.write_text(json.dumps(dict(hooks=dict(SessionStart=[group]))))

        def run(code=0):
            result = subprocess.run([ROOT / "link.sh"], env=dict(os.environ, HOME=str(self.d)),
                                    capture_output=True, text=True)
            self.assertEqual(result.returncode, code, result.stdout + result.stderr)
            return result.stdout + result.stderr

        run()
        self.assertNotIn("linked ", run())
        self.assertFalse((claude / "agents/*.md").is_symlink())
        for folder in (".gemini", ".gemini/config"):
            link = self.d / folder / "GEMINI.md"
            self.assertTrue(link.is_symlink())
            self.assertTrue(link.samefile(root / "AGENTS.md"))
        gemini = self.d / ".gemini/config/skills"
        self.assertFalse((gemini / "answer-me-with-html").is_symlink())
        for folder in (claude / "skills", gemini):
            self.assertEqual((folder / "demo").resolve(strict=True), root / "skills/demo")
        link = claude / "skills/demo"
        link.unlink()
        link.symlink_to("missing/target")
        self.assertIn("DRIFT", run(1))
        self.assertEqual(os.readlink(link), "missing/target")
        link.unlink()
        link.write_text("keep")
        self.assertIn("BLOCKED", run(1))
        self.assertEqual(link.read_text(), "keep")
        link.unlink()
        settings.write_text(json.dumps(dict(other=hook)))
        self.assertIn("Missing compact", run(1))

    def test_history(self):
        plan = SKILLS / "living-plan"
        path = self.d / "history.tsv"
        for value in ("open", "verified"):
            subprocess.run(["bash",plan / "scripts/log.sh",path,"phase","ruling","why",
                            "evidence:1",value],check=True)
        rows = path.read_text().splitlines()
        self.assertEqual(rows[0],(plan / "references/decision-log-template.tsv").read_text().strip())
        self.assertEqual([row.split("\t")[-1] for row in rows[1:]],["open","verified"])


if __name__ == "__main__":
    unittest.main()
