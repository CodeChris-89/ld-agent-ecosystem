#!/usr/bin/env python3
"""Validate Langdock SKILL.md files and package each skill directory into a .zip bundle.

Enforces official Langdock Skill upload constraints:
- YAML frontmatter required with `name` (<= 64 chars)
- Optional `slug` (<= 100 chars, lowercase letters, digits, dashes only)
- Optional `description` (<= 1,024 chars; required by our L&D quality bar for reliable routing)
- Non-empty Markdown instructions body (<= 50,000 chars)
- Allowed supporting file extensions and <= 20 MB uncompressed / <= 5 MB per file
"""

from __future__ import annotations

import re
import sys
import zipfile
from pathlib import Path

import guardrails

ALLOWED_EXTENSIONS = {
    ".md", ".mdx", ".txt", ".py", ".sh", ".js", ".ts", ".json", ".yaml", ".yml",
    ".toml", ".csv", ".sql", ".xml", ".xsd", ".html", ".css", ".svg", ".pdf",
    ".docx", ".xlsx", ".pptx", ".png", ".jpg", ".jpeg", ".gif", ".webp",
}

SLUG_PATTERN = re.compile(r"^[a-z0-9-]+$")
FRONTMATTER_PATTERN = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n(.*)\Z", re.DOTALL)


def parse_simple_yaml(yaml_block: str) -> dict[str, str]:
    """Parse flat key: value YAML frontmatter (including quoted or folded strings)."""
    data: dict[str, str] = {}
    current_key: str | None = None
    multiline_mode: str | None = None
    buffer: list[str] = []

    def flush() -> None:
        nonlocal current_key, multiline_mode, buffer
        if current_key is not None:
            joiner = " " if multiline_mode in {">", ">-"} else "\n"
            data[current_key] = joiner.join(buffer).strip()
        current_key = None
        multiline_mode = None
        buffer = []

    for raw_line in yaml_block.splitlines():
        if raw_line.strip() == "" or raw_line.lstrip().startswith("#"):
            if current_key is not None and multiline_mode is not None:
                buffer.append("")
            continue
        if current_key is not None and (raw_line.startswith("  ") or raw_line.startswith("\t")):
            buffer.append(raw_line.strip())
            continue

        flush()
        if ":" not in raw_line:
            raise ValueError(f"Invalid YAML frontmatter line: {raw_line!r}")
        key, val = raw_line.split(":", 1)
        key = key.strip()
        val = val.strip()
        if val in {"|", "|-", ">", ">-"}:
            current_key = key
            multiline_mode = val
            buffer = []
        else:
            if len(val) >= 2 and ((val[0] == val[-1] == '"') or (val[0] == val[-1] == "'")):
                val = val[1:-1]
            data[key] = val

    flush()
    return data


def validate_skill_dir(skill_dir: Path) -> tuple[list[str], dict[str, str], int]:
    errors: list[str] = []
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        return [f"{skill_dir.name}: Missing SKILL.md"], {}, 0

    content = skill_md.read_text(encoding="utf-8")
    match = FRONTMATTER_PATTERN.match(content)
    if not match:
        return [f"{skill_dir.name}: SKILL.md must begin with a YAML frontmatter block (`---` ... `---`)."], {}, 0

    yaml_text, body = match.groups()
    try:
        meta = parse_simple_yaml(yaml_text)
    except ValueError as exc:
        return [f"{skill_dir.name}: {exc}"], {}, 0

    name = meta.get("name", "")
    slug = meta.get("slug", "")
    description = meta.get("description", "")
    body_stripped = body.strip()

    if not name:
        errors.append(f"{skill_dir.name}: `name` is required in frontmatter.")
    elif len(name) > 64:
        errors.append(f"{skill_dir.name}: `name` exceeds 64 chars ({len(name)}).")

    if not slug:
        errors.append(f"{skill_dir.name}: `slug` should be explicitly set for clean Langdock upserts.")
    elif len(slug) > 100 or not SLUG_PATTERN.match(slug):
        errors.append(f"{skill_dir.name}: `slug` ({slug!r}) must be <=100 lowercase alphanumeric/dash chars.")
    elif slug != skill_dir.name:
        errors.append(f"{skill_dir.name}: `slug` ({slug!r}) does not match folder name ({skill_dir.name!r}).")

    if not description:
        errors.append(f"{skill_dir.name}: `description` is required so Langdock knows when to activate the Skill.")
    elif len(description) > 1024:
        errors.append(f"{skill_dir.name}: `description` exceeds 1,024 chars ({len(description)}).")

    if not body_stripped:
        errors.append(f"{skill_dir.name}: Instructions body after frontmatter cannot be empty.")
    elif len(body_stripped) > 50000:
        errors.append(f"{skill_dir.name}: Instructions body exceeds 50,000 chars ({len(body_stripped)}).")

    total_bytes = 0
    files = sorted(p for p in skill_dir.rglob("*") if p.is_file())
    if len(files) > 200:
        errors.append(f"{skill_dir.name}: Exceeds 200 files limit ({len(files)}).")

    for file_path in files:
        size = file_path.stat().st_size
        total_bytes += size
        if size > 5 * 1024 * 1024:
            errors.append(f"{skill_dir.name}: File {file_path.name} exceeds 5 MB limit.")
        if file_path.suffix.lower() not in ALLOWED_EXTENSIONS:
            errors.append(f"{skill_dir.name}: Disallowed file extension on {file_path.name}.")

    if total_bytes > 20 * 1024 * 1024:
        errors.append(f"{skill_dir.name}: Uncompressed total exceeds 20 MB ({total_bytes} bytes).")

    return errors, meta, len(body_stripped)


# The central guardrail table ships inside this skill's bundle (see docs/guardrails.md).
GUARDRAILS_SKILL = "pedagogy-and-brand-voice"


def package_skill(skill_dir: Path, out_dir: Path) -> Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    zip_path = out_dir / f"{skill_dir.name}.zip"
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for file_path in sorted(skill_dir.rglob("*")):
            if file_path.is_file():
                arcname = Path(skill_dir.name) / file_path.relative_to(skill_dir)
                zf.write(file_path, arcname.as_posix())
        if skill_dir.name == GUARDRAILS_SKILL:
            zf.write(guardrails.TABLE_FILE, f"{skill_dir.name}/references/guardrails.md")
    return zip_path


def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent
    skills_root = repo_root / "skills"
    dist_skills = repo_root / "dist" / "skills"

    skill_dirs = sorted(p for p in skills_root.iterdir() if p.is_dir()) if skills_root.is_dir() else []
    if not skill_dirs:
        print("No skill directories found under skills/.")
        return 0

    all_errors: list[str] = [f"guardrails: {p}" for p in guardrails.check(guardrails.read_table())]
    print(f"{'SKILL SLUG':<28} {'NAME':<36} {'DESC':>6} {'BODY':>7}  BUNDLE")
    print("-" * 98)

    for skill_dir in skill_dirs:
        errors, meta, body_len = validate_skill_dir(skill_dir)
        if errors:
            all_errors.extend(errors)
            continue
        zip_path = package_skill(skill_dir, dist_skills)
        desc_len = len(meta.get("description", ""))
        print(
            f"{skill_dir.name:<28} {meta.get('name', ''):<36} "
            f"{desc_len:>4}/1024 {body_len:>5}/50k  {zip_path.relative_to(repo_root)}"
        )

    if all_errors:
        print("\nVALIDATION ERRORS:", file=sys.stderr)
        for err in all_errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(f"\nSuccessfully validated and packaged {len(skill_dirs)} skill(s) into {dist_skills.relative_to(repo_root)}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
