"""Offline fixture validator and deterministic assertions."""
import argparse
import json
import sys
import unicodedata
from pathlib import Path

REQUIRED = {"id", "language", "input", "output", "checks"}
CHECKS = {"contains", "not_contains", "exact", "nfc", "json_keys"}

def evaluate(case):
    if not isinstance(case, dict) or not REQUIRED.issubset(case):
        return {"id": case.get("id", "unknown") if isinstance(case, dict) else "unknown",
                "status": "ERROR", "details": ["Missing required fields"]}
    if not isinstance(case["id"], str) or not isinstance(case["language"], str) or not isinstance(case["input"], str) or not isinstance(case["output"], str) or not isinstance(case["checks"], list):
        return {"id": str(case["id"]), "status": "ERROR", "details": ["Invalid field types"]}
    output = case["output"]
    details = []
    for check in case["checks"]:
        if not isinstance(check, dict) or check.get("type") not in CHECKS:
            details.append("Unsupported check")
            continue
        typ = check["type"]
        value = check.get("value")
        if typ in ("contains", "not_contains", "exact") and not isinstance(value, str):
            details.append(f"{typ}: value must be a string")
        elif typ == "contains" and value not in output:
            details.append(f"Missing text: {value!r}")
        elif typ == "not_contains" and value in output:
            details.append(f"Forbidden text found: {value!r}")
        elif typ == "exact" and output != value:
            details.append("Exact text mismatch")
        elif typ == "nfc" and output != unicodedata.normalize("NFC", output):
            details.append("Output not Unicode NFC normalized")
        elif typ == "json_keys":
            if not isinstance(value, list) or not all(isinstance(k, str) for k in value):
                details.append("json_keys: value must be a list of strings")
            else:
                try:
                    obj = json.loads(output)
                    if not isinstance(obj, dict) or not all(k in obj for k in value):
                        details.append("Required JSON keys missing")
                except json.JSONDecodeError:
                    details.append("Output is not valid JSON")
    return {"id": case["id"], "language": case["language"],
            "status": "FAIL" if details else "PASS", "details": details}

def main(argv=None):
    p = argparse.ArgumentParser(description="Validate recorded multilingual AI outputs offline")
    p.add_argument("fixture", type=Path)
    p.add_argument("--report", type=Path)
    args = p.parse_args(argv)
    try:
        cases = json.loads(args.fixture.read_text(encoding="utf-8"))
        if not isinstance(cases, list):
            raise ValueError("Fixture root must be an array")
        results = [evaluate(case) for case in cases]
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    report = {"total": len(results), "passed": sum(r["status"] == "PASS" for r in results),
              "failed": sum(r["status"] == "FAIL" for r in results),
              "errors": sum(r["status"] == "ERROR" for r in results),
              "results": results}
    for r in results:
        print(f'{r["status"]:5} {r["id"]}')
    print(f'{report["passed"]}/{report["total"]} passed')
    if args.report:
        args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    return 1 if report["failed"] or report["errors"] else 0

if __name__ == "__main__":
    raise SystemExit(main())
