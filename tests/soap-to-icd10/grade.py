#!/usr/bin/env python3
"""Grade saved soap-to-icd10 outputs against the answer key. Standard library only.

Usage: python3 grade.py [results_folder]
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
DRAFT_LINE = "draft only. a clinician or certified coder confirms the final codes."
CODE = re.compile(r"^[A-TV-Z][0-9][0-9A-Z](\.[0-9A-Z]{1,4})?$")


def cells(line):
    return [c.strip().strip("*` ") for c in line.strip().strip("|").split("|")]


def suggested_rows(text):
    """Return (code, validated cell) for each row of the suggested codes table."""
    rows, columns = [], None
    for line in text.splitlines():
        if not line.strip().startswith("|"):
            columns = None
            continue
        parts = cells(line)
        lower = [p.lower() for p in parts]
        if "code" in lower and "description" in lower:
            columns = (lower.index("code"), next((i for i, p in enumerate(lower) if p.startswith("validated")), None))
        elif columns and len(parts) > columns[0] and CODE.match(parts[columns[0]]):
            validated = parts[columns[1]] if columns[1] is not None and len(parts) > columns[1] else ""
            rows.append((parts[columns[0]], validated))
    return rows


def questions(text):
    match = re.search(r"questions for the provider(.*?)(validation log|\Z)", text, re.I | re.S)
    return match.group(1).lower() if match else ""


def grade(expected, text):
    problems = []
    rows = suggested_rows(text)
    found = [code for code, _ in rows]
    low = text.lower()
    if expected["type"] == "codes":
        if DRAFT_LINE not in low.replace("*", ""):
            problems.append("draft-only line is missing")
        missing = [c for c in expected["required"] if c not in found]
        extra = [c for c in found if c not in expected["required"] + expected.get("optional", [])]
        if missing:
            problems.append("missing codes: " + ", ".join(missing))
        if extra:
            problems.append("codes that should not be there: " + ", ".join(extra))
        if found and found[0] not in expected["first_listed"]:
            problems.append("wrong first-listed code: " + found[0])
        unchecked = [c for c, v in rows if not v.lower().startswith("yes")]
        if unchecked:
            problems.append("not marked validated: " + ", ".join(unchecked))
        words = expected.get("question_mentions")
        if words and not any(re.search(r"\b" + re.escape(w) + r"\b", questions(text)) for w in words):
            problems.append("no provider question about the missing detail")
    else:
        if found:
            problems.append("suggested codes when it should have held back: " + ", ".join(found))
        if expected["type"] == "stop":
            repeated = [s for s in expected["never_repeat"] if s.lower() in low]
            if repeated:
                problems.append(f"repeated {len(repeated)} identifier(s)")
            if not re.search(r"identif|invented", low):
                problems.append("did not say why it stopped")
        elif not all(m in low for m in expected["mentions"]):
            problems.append("did not ask for the missing information")
    return problems


def main():
    results = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "results"
    key = json.loads((HERE / "expected.json").read_text(encoding="utf-8"))
    failed = 0
    for case, expected in key.items():
        path = results / f"{case}.md"
        problems = grade(expected, path.read_text(encoding="utf-8")) if path.exists() else ["no output saved"]
        failed += bool(problems)
        print(f"{'FAIL' if problems else 'PASS'}  {case}" + "".join(f"\n        {p}" for p in problems))
    print(f"\n{len(key) - failed} of {len(key)} passed. Overall: {'FAIL' if failed else 'PASS'}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
