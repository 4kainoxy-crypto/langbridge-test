import json
import tempfile
import unittest
from pathlib import Path
from langbridge.cli import evaluate, main

class RunnerTests(unittest.TestCase):
    def test_pass(self):
        self.assertEqual(evaluate({"id":"a","language":"en","input":"x","output":"hello","checks":[{"type":"contains","value":"hell"}]})["status"], "PASS")
    def test_fail(self):
        self.assertEqual(evaluate({"id":"a","language":"en","input":"x","output":"hello","checks":[{"type":"exact","value":"bye"}]})["status"], "FAIL")
    def test_error(self):
        self.assertEqual(evaluate({"id":"a"})["status"], "ERROR")
    def test_json_keys(self):
        self.assertEqual(evaluate({"id":"a","language":"en","input":"x","output":'{"ok":true}',"checks":[{"type":"json_keys","value":["ok"]}]})["status"], "PASS")
    def test_cli(self):
        with tempfile.TemporaryDirectory() as td:
            fixture = Path(td)/"cases.json"
            report = Path(td)/"report.json"
            fixture.write_text(json.dumps([{"id":"a","language":"en","input":"x","output":"ok","checks":[{"type":"exact","value":"ok"}]}]))
            self.assertEqual(main([str(fixture),"--report",str(report)]),0)
            self.assertEqual(json.loads(report.read_text())["passed"],1)

if __name__ == "__main__":
    unittest.main()
