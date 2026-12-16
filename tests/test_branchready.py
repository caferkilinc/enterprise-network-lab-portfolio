"""Tüm vakalar geçici klasörde üretilen örnek verilerdir."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from tools import branchready

ROOT = Path(__file__).resolve().parents[1]


class AcceptanceTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name) / "run"
        self.folder.mkdir()
        self.source = self.folder / "input.json"
        self.tests = {}
        self.data = {"example": False, "client": "PC-A", "tests": self.tests}
        for key in ("T03", "T04", "T05"):
            name = f"{key}.txt"
            (self.folder / name).write_text("Örnek kanıt", encoding="utf-8")
            self.tests[key] = {"status": "PASS", "observed": "Örnek", "evidence": name}

    def report(self):
        self.source.write_text(json.dumps(self.data), encoding="utf-8")
        return branchready.render(self.source)

    def cli(self, *args):
        return subprocess.run(
            [sys.executable, str(ROOT / "tools/branchready.py"), str(self.source), *args],
            cwd=self.folder.parent, capture_output=True, text=True,
        )

    def test_all_pass(self):
        report = self.report()
        self.assertIn("**Teslime hazır**", report)
        for key in self.tests:
            self.assertIn(f"| {key} |", report)
            self.assertIn(f"{key}.txt", report)
        self.assertIn("portal.lab.test", report)
        self.assertEqual(self.cli().stdout, report)

    def test_failure(self):
        self.tests["T04"]["status"] = "FAIL"
        report = self.report()
        self.assertIn("Teslime hazır değil", report)
        self.assertIn("| FAIL |", report)

    def test_not_run_or_omitted(self):
        self.tests["T05"] = {"status": "NOT_RUN"}
        self.tests.pop("T03")
        report = self.report()
        self.assertEqual(report.count("| NOT_RUN |"), 2)
        self.assertIn("Teslime hazır değil", report)

    def test_missing_evidence_despite_pass(self):
        (self.folder / "empty.txt").touch()
        self.tests["T03"].pop("evidence")
        self.assertIn("Teslime hazır değil", self.report())
        for name in ["", "  ", "absent.png", "empty.txt", ".", "input.json"]:
            with self.subTest(name=name):
                self.tests["T03"]["evidence"] = name
                self.assertIn("Teslime hazır değil", self.report())

    def test_outside_evidence(self):
        outside = self.folder.parent / "outside.txt"
        outside.write_text("Örnek", encoding="utf-8")
        (self.folder / "link").symlink_to(outside)
        for name in ("../outside.txt", str(outside), "link", "https://example.test/test"):
            self.tests["T04"]["evidence"] = name
            with self.assertRaises(ValueError):
                self.report()

    def test_invalid_fields(self):
        for row in (None, [], {}, {"status": "OK"}, {"status": "PASS"},
                    {"status": "PASS", "observed": " "}, {"status": "FAIL", "observed": 1},
                    {"status": "NOT_RUN", "evidence": []}, {"status": "PASS", "extra": 1}):
            self.tests["T04"] = row
            with self.subTest(row=row), self.assertRaises(ValueError):
                self.report()

    def test_schema(self):
        for field, value in (("client", "PC-Z"), ("example", "false"), ("tests", []),
                             ("tests", {"T06": {}}), ("unknown", None)):
            original = self.data
            self.data = dict(original, **{field: value})
            with self.subTest(field=field), self.assertRaises(ValueError):
                self.report()
            self.data = original

    def test_cli_rejects_invalid_json_without_report(self):
        for raw in ('{', '{"example":true,"client":"PC-A","tests":{"T03":{},"T03":{}}}'):
            self.source.write_text(raw, encoding="utf-8")
            result = self.cli("-o", "invalid.md")
            self.assertEqual(result.returncode, 2)
            self.assertFalse((self.folder.parent / "invalid.md").exists())
            self.assertNotIn("Traceback", result.stderr)

    def test_cli_preserves_existing_report(self):
        report = self.report()
        target = self.folder / "result.md"
        self.assertEqual(self.cli("-o", target).returncode, 0)
        self.tests["T03"]["status"] = "FAIL"
        self.report()
        self.assertEqual(self.cli("-o", target).returncode, 2)
        self.assertEqual(target.read_text(encoding="utf-8"), report)

    def test_markdown(self):
        self.tests["T05"]["observed"] = "A|B\n<img> ![link](adres)"
        self.assertIn(r"A\|B &lt;img&gt; !\[link\](adres)", self.report())

    def test_example_label(self):
        self.data["example"] = True
        self.assertIn("gerçek ölçüm içermez", self.report())
        report = branchready.render(ROOT / "examples/branchready/ornek.json")
        self.assertIn("ÖRNEK", report)
        self.assertIn("Teslime hazır değil", report)
        self.assertNotIn("geçerli kanıt bulunamadı", report)


if __name__ == "__main__":
    unittest.main()
