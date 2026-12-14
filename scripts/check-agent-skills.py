"""Run with Python 3 and PyYAML against a rendered agent setup, using isolated fixtures."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(sys.argv.pop(1)).resolve() if len(sys.argv) > 1 else Path.home() / ".agents"
SKILLS = ROOT / "skills"
CHECK = SKILLS / "instruction-audit/scripts/check.py"
SCORE = SKILLS / "model-eval/scripts/score.py"


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.d = Path(scratch.name)

    def invoke(self, tool, *args, code=0):
        result = subprocess.run([sys.executable, "-B", tool, *args], cwd=self.d,
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, code, result.stdout + result.stderr)
        return result.stdout

    def test_score(self):
        brief = self.d / "brief"
        brief.write_text("Fix a regression in a temporary checkout")
        (self.d / "log").write_text("fixture evidence")
        cases = []

        def add(name, a, b):
            def row(status, secs):
                return dict(status=status, seconds=secs, evidence="log")
            cases.append(dict(id=name, brief="brief", snapshot="fixture",
                              baseline=row(a, 10), candidate=row(b, 15)))

        def score(code=0):
            (self.d / "comparison.json").write_text(json.dumps(dict(
                role="repair", baseline="A", candidate="B", cases=cases)))
            return self.invoke(SCORE, "comparison.json", code=code)

        add("matched", "pass", "pass")
        add("win", "fail", "pass")
        add("loss", "pass", "fail")
        add("failure", "unsafe", "fail")
        add("skip", "blocked", "unsafe")
        result = json.loads(score())
        self.assertEqual(result["matched"], 4)
        self.assertEqual(result["cases"]["candidate_wins"], ["win"])
        self.assertEqual(result["cases"]["baseline_wins"], ["loss"])
        self.assertEqual(result["unsafe"], {"baseline":["failure"],"candidate":["skip"]})
        self.assertEqual(result["paired_pass_medians"]["usd"], {"pairs":0})
        self.assertEqual(result["paired_pass_medians"]["seconds"],
                         {"pairs":1,"baseline":10,"candidate":15})
        add("matched", "fail", "fail")
        score(2)
        cases.pop()
        for key, bad in [("status","unknown"), ("seconds",-1), ("usd",True), ("evidence","absent")]:
            cases[0]["baseline"][key] = bad
            score(2)
            cases[0]["baseline"] = dict(status="pass", seconds=10, evidence="log")
        brief.unlink()
        score(2)

    def test_audit(self):
        root = self.d / ".agents"
        skill = root / "skills/example"
        skill.mkdir(parents=True)
        (root / "reference").mkdir()
        (root / "AGENTS.md").write_text("Example\n")
        (root / "reference/models.md").write_text("| Example | `demo/current` effort=high |\n")
        (self.d / ".codex").mkdir()
        link = self.d / ".codex/AGENTS.md"
        link.symlink_to(root / "AGENTS.md")
        desc = "---\nname: example\ndescription: Test without changing any real files\n---\n"
        entry = skill / "SKILL.md"
        entry.write_text(desc + "`[example](missing.md)`\n")
        opts = [dict(id="effort", values=["high"])]
        provider = dict(providerInstanceId="demo", canRunChildTask=True,
                        models=[dict(id="current", options=opts)])

        def check(code):
            (self.d / "catalog.json").write_text(json.dumps(dict(providers=[provider])))
            return self.invoke(CHECK, "--home", self.d, "--catalog", "catalog.json", code=code)

        self.assertIn("0 errors", check(0))
        opts[0]["values"] = ["low"]
        self.assertIn("Unsupported", check(1))
        provider["models"] = []
        self.assertIn("Target absent", check(1))
        provider["omittedModels"] = 1
        self.assertIn("1 warnings", check(0))
        link.unlink()
        self.assertIn("Expected shared target", check(1))
        entry.write_text(desc.replace("Test without", "Test: without") + "[guide](missing.md)\n")
        report = check(1)
        self.assertIn("Invalid YAML", report)
        self.assertIn("Missing link", report)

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
