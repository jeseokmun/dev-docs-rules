#!/usr/bin/env python3
"""Fail when a DEV template is not in the four-part, reader-first shape."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import re

from docs_common import cli, load_object, read_text

H2 = ["읽는 사람과 목적", "잘 쓴 문서의 기준", "쓰는 법", "복사용 본문"]
MAX_OUTSIDE_LINES = 45
BODY = re.compile(r"^```markdown[ \t]*\n.*?^```[ \t]*$\n?", re.M | re.S)
BANNED = [
    ("HC-", re.compile(r"HC-")),
    ("TOOL-PY", re.compile(r"TOOL-PY")),
    ("TOOL-EXIT", re.compile(r"TOOL-EXIT")),
    ("fact-owners", re.compile(r"fact-owners")),
    ("W3C", re.compile(r"W3C")),
    ("WCAG", re.compile(r"WCAG")),
    ("RFC", re.compile(r"RFC[\s-]*\d")),
    ("ECMA", re.compile(r"ECMA")),
    ("Nielsen", re.compile(r"Nielsen")),
    ("Fowler", re.compile(r"Fowler")),
    ("Cockburn", re.compile(r"Cockburn")),
    ("Krause", re.compile(r"Krause")),
    ("Nygard", re.compile(r"Nygard")),
    ("Simon Brown", re.compile(r"Simon Brown")),
    ("Google developer", re.compile(r"Google developer", re.I)),
    ("Diátaxis", re.compile(r"Di[aá]taxis")),
    ("arc42", re.compile(r"arc42", re.I)),
]


def how_rows(outside):
    """Return the (절, 필수) pairs of the table under `## 쓰는 법`."""
    section = re.search(r"^## 쓰는 법[ \t]*\n(.*?)(?=^## |\Z)", outside, re.M | re.S)
    rows = []
    for line in (section[1].splitlines() if section else []):
        if not line.startswith("|") or re.fullmatch(r"[|:\-\s]+", line):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if cells[:2] == ["절", "필수"]:
            continue
        rows.append((cells[0], cells[1] if len(cells) > 1 else ""))
    return rows


def check_template(name, text, schema):
    fails = []
    bodies = BODY.findall(text)
    if len(bodies) != 1:
        fails.append(f"SHAPE_STRUCTURE {name}: markdown blocks={len(bodies)}, expected 1")
    outside = BODY.sub("", text)
    headings = [h.strip() for h in re.findall(r"^## +(.+)$", outside, re.M)]
    if headings != H2:
        fails.append(f"SHAPE_STRUCTURE {name}: {headings}")
    body_lines = sum(len(b.splitlines()) - 2 for b in bodies)
    outside_lines = len(text.splitlines()) - body_lines
    if outside_lines > MAX_OUTSIDE_LINES:
        fails.append(f"SHAPE_LENGTH {name}: {outside_lines} lines outside the copyable body, max {MAX_OUTSIDE_LINES}")
    expected = {f["label"]: "필수" for f in schema.get("required", [])}
    expected.update({f["label"]: "선택" for f in schema.get("optional", [])})
    expected["미결"] = "—"
    rows = how_rows(outside)
    labels = [label for label, _ in rows]
    for label in sorted({x for x in labels if labels.count(x) > 1}):
        fails.append(f"SHAPE_HOW {name}: duplicate row {label}")
    for label in expected:
        if label not in labels:
            fails.append(f"SHAPE_HOW {name}: missing row {label}")
    for label, mark in rows:
        if label not in expected:
            fails.append(f"SHAPE_HOW {name}: unknown row {label}")
        elif mark != expected[label]:
            fails.append(f"SHAPE_HOW {name}: {label} is marked {mark or '(empty)'}, schema says {expected[label]}")
    for word, pattern in BANNED:
        if pattern.search(text):
            fails.append(f"SHAPE_BANNED {name}: {word}")
    return fails


def check(package):
    package = Path(package)
    root = package / "_templates"
    if not root.is_dir():
        raise ValueError("templates directory is missing")
    fails = []
    for path in sorted(root.glob("DEV-*.md")):
        match = re.match(r"DEV-\d+", path.name)
        schema = package / "_schemas" / f"{match[0] if match else path.stem}.schema.json"
        if not schema.is_file():
            fails.append(f"SHAPE_SCHEMA_MISSING {path.name}")
            continue
        fails += check_template(path.name, read_text(path), load_object(schema))
    return fails


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--package", type=Path, default=Path(__file__).resolve().parents[1])
    group = ap.add_mutually_exclusive_group()
    group.add_argument("--summary-only", action="store_true")
    group.add_argument("--json", action="store_true")
    args = ap.parse_args()
    package = args.package.resolve()
    if not package.is_dir():
        ap.error("package must be a directory")
    fails = check(package)
    ok = not fails
    summary = f"SUMMARY template_shape_check status={'PASS' if ok else 'FAIL'} fail_n={len(fails)}"
    if args.json:
        print(json.dumps(
            dict(tool="template_shape_check", ok=ok, fail_n=len(fails), fails=fails, summary=summary),
            ensure_ascii=False,
        ))
    else:
        print(summary)
        if not args.summary_only:
            print("\n".join(fails))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(cli(main))
