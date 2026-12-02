#!/usr/bin/env python3
"""Keep design guardrail numbers in sync with docs/guardrails.md.

Every repeated guardrail number in skills/, agents/ and docs/ carries a tag such
as `15 minutes [G1]`. The tagged number is the last number (or range like 4–7)
before the tag, after any earlier tag on the same line.

Usage:
  python3 scripts/guardrails.py check          # report tags that differ from the table
  python3 scripts/guardrails.py set G1 12      # change the table and every tagged copy
  python3 scripts/guardrails.py list           # show the table values and tag counts
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
TABLE_FILE = REPO_ROOT / "docs" / "guardrails.md"
SCAN_DIRS = ("skills", "agents", "docs")
TAG = re.compile(r"\[(G\d+)\]")
VALUE = re.compile(r"\d+(?:\s*[–-]\s*\d+)?(?!\d)")
ROW = re.compile(r"^\|\s*(G\d+)\s*\|([^|]*)\|\s*([^|]+?)\s*\|")


def norm(value: str) -> str:
    return re.sub(r"\s*[–-]\s*", "–", value.strip())


def read_table() -> dict[str, str]:
    values: dict[str, str] = {}
    for line in TABLE_FILE.read_text(encoding="utf-8").splitlines():
        m = ROW.match(line)
        if m:
            values[m.group(1)] = norm(m.group(3))
    return values


def scanned_files() -> list[Path]:
    files: list[Path] = []
    for d in SCAN_DIRS:
        files.extend(p for p in sorted((REPO_ROOT / d).rglob("*.md")) if p != TABLE_FILE)
    return files


def tagged_values(line: str):
    """Yield (tag_id, value_match_or_None) for each tag in a line."""
    start = 0
    for tag in TAG.finditer(line):
        matches = list(VALUE.finditer(line, start, tag.start()))
        yield tag.group(1), (matches[-1] if matches else None)
        start = tag.end()


def check(values: dict[str, str]) -> list[str]:
    problems: list[str] = []
    for path in scanned_files():
        rel = path.relative_to(REPO_ROOT)
        for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            for gid, m in tagged_values(line):
                if gid not in values:
                    problems.append(f"{rel}:{n}: unknown guardrail [{gid}]")
                elif m is None:
                    problems.append(f"{rel}:{n}: [{gid}] has no number before it")
                elif norm(m.group()) != values[gid]:
                    problems.append(f"{rel}:{n}: [{gid}] says {m.group()}, table says {values[gid]}")
    return problems


def set_value(gid: str, new: str) -> int:
    new = norm(new)
    lines = TABLE_FILE.read_text(encoding="utf-8").splitlines(keepends=True)
    found = False
    for i, line in enumerate(lines):
        m = ROW.match(line)
        if m and m.group(1) == gid:
            lines[i] = line[: m.start(3)] + new + line[m.end(3):]
            found = True
    if not found:
        raise SystemExit(f"{gid} is not in {TABLE_FILE.relative_to(REPO_ROOT)}")
    TABLE_FILE.write_text("".join(lines), encoding="utf-8")

    changed = 0
    for path in scanned_files():
        text = path.read_text(encoding="utf-8")
        out = []
        for line in text.splitlines(keepends=True):
            edits = [m for tag, m in tagged_values(line) if tag == gid and m is not None]
            for m in reversed(edits):
                line = line[: m.start()] + new + line[m.end():]
                changed += 1
            out.append(line)
        new_text = "".join(out)
        if new_text != text:
            path.write_text(new_text, encoding="utf-8")
    return changed


def main(argv: list[str]) -> int:
    cmd = argv[1] if len(argv) > 1 else "check"
    if cmd == "set" and len(argv) == 4:
        count = set_value(argv[2].upper(), argv[3])
        print(f"Set {argv[2].upper()} = {norm(argv[3])} in the table and {count} tagged place(s).")
        return 1 if check(read_table()) else 0
    values = read_table()
    if cmd == "list":
        counts = {g: 0 for g in values}
        for path in scanned_files():
            for line in path.read_text(encoding="utf-8").splitlines():
                for gid, _ in tagged_values(line):
                    counts[gid] = counts.get(gid, 0) + 1
        for gid, val in values.items():
            print(f"{gid:<4} {val:<10} {counts[gid]} tagged place(s)")
        return 0
    if cmd == "check":
        problems = check(values)
        for p in problems:
            print(p, file=sys.stderr)
        if not problems:
            print(f"Guardrails in sync ({len(values)} values).")
        return 1 if problems else 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
