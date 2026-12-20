#!/usr/bin/env python3
"""Offline validation of versioned BibTeX and manuscript citations."""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

BIB_START = re.compile(r"(?im)^[ \t]*@([A-Za-z]+)\s*[{(]")
BIB_ENTRY = re.compile(r"(?im)^[ \t]*@([A-Za-z]+)\s*[{(]\s*([^,\s{}()]+)\s*,")
BIB_SPECIAL = {"string", "preamble", "comment"}
CITATION = re.compile(
    r"\\(?:cite(?:t|p|author|year|yearpar|alp|alt)?|autocite|parencite|"
    r"textcite|footcite|nocite)\*?\s*(?:\[[^\]]*\]\s*){0,2}\{([^{}]+)\}"
)
PRIVATE_FIELD = re.compile(
    r"(?im)^[ \t]*(?:file|files|attachment|attachments|annotation|annote|pdf)\s*="
)
KEY = re.compile(r"[A-Za-z0-9][A-Za-z0-9_:+./-]*\Z")


def without_tex_comments(value: str) -> str:
    lines = []
    for line in value.splitlines():
        for i, char in enumerate(line):
            if char != "%":
                continue
            backslashes = 0
            p = i - 1
            while p >= 0 and line[p] == "\\":
                backslashes += 1
                p -= 1
            if backslashes % 2 == 0:
                line = line[:i]
                break
        lines.append(line)
    return "\n".join(lines)


def used_keys(manuscript: Path) -> set[str]:
    cited = set()
    for file in sorted(manuscript.rglob("*")):
        if file.is_symlink() or not file.is_file() or file.suffix not in (".tex", ".qmd", ".md"):
            continue
        if file.stat().st_size > 1_000_000:
            continue
        content = file.read_text(encoding="utf-8")
        if file.suffix == ".tex":
            for cited_group in CITATION.findall(without_tex_comments(content)):
                cited.update(k.strip() for k in cited_group.split(",")
                             if k.strip() and k.strip() != "*")
        else:
            for bracket in re.findall(r"\[[^\]\n]*@[^\]\n]+\]", content):
                cited.update(re.findall(r"(?<![A-Za-z0-9])@([A-Za-z0-9_:+./-]+)", bracket))
    return cited


def bibliography_keys(content: str) -> tuple[set[str], list[str]]:
    found: set[str] = set()
    errors: list[str] = []
    parsed = 0
    for match in BIB_ENTRY.finditer(content):
        if match.group(1).lower() in BIB_SPECIAL:
            continue
        parsed += 1
        key = match.group(2)
        if not KEY.fullmatch(key):
            errors.append(f"Unsafe BibTeX citation key: {key}")
        if key in found:
            errors.append(f"Duplicate BibTeX citation key: {key}")
        found.add(key)
    expected = sum(m.group(1).lower() not in BIB_SPECIAL for m in BIB_START.finditer(content))
    if parsed < expected:
        errors.append("Unparseable BibTeX entry header")
    if PRIVATE_FIELD.search(content):
        errors.append("BibTeX contains attachment/annotation field; disable export")
    return found, errors


def validate_manuscript(manuscript: Path) -> list[str]:
    errors = []
    filename = "references.bib"
    bib = manuscript / filename
    if bib.is_symlink() or not bib.is_file():
        return sorted(set(errors + [f"Missing bibliography: {filename}"]))
    if bib.stat().st_size > 8_000_000:
        return sorted(set(errors + ["Bibliography exceeds review size limit"]))
    try:
        available, issues = bibliography_keys(bib.read_text(encoding="utf-8"))
        needed = used_keys(manuscript)
    except (OSError, UnicodeError):
        return sorted(set(errors + ["Unreadable bibliography/manuscript source"]))
    errors.extend(issues)
    errors.extend(f"Missing citation key: {key}" for key in sorted(needed - available))
    main_tex = manuscript / "main.tex"
    if main_tex.is_file() and not main_tex.is_symlink():
        declarations = re.findall(
            r"\\bibliography\s*\{([^{}]+)\}",
            without_tex_comments(main_tex.read_text(encoding="utf-8")),
        )
        if declarations:
            declared = {part.strip() for item in declarations
                        for part in item.split(",") if part.strip()}
            if declared != {Path(filename).stem}:
                errors.append("LaTeX bibliography must use references.bib")
    if needed and not available:
        errors.append("Bibliography is empty for cited manuscript")
    return sorted(set(errors))


def validate_root(root: Path) -> tuple[list[str], int]:
    errors: list[str] = []
    found = 0
    manuscript_root = root / "manuscripts"
    if not manuscript_root.is_dir():
        return errors, found
    for path in sorted(manuscript_root.iterdir()):
        if path.is_symlink() or not path.is_dir() or not (path / "main.tex").is_file():
            continue
        found += 1
        errors.extend(f"{path.name}: {issue}" for issue in validate_manuscript(path))
    return errors, found


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    args = parser.parse_args(argv)
    problems, count = validate_root(args.root)
    for issue in problems:
        print("FAIL:", issue)
    print(f"bibliography-contract: {'FAIL' if problems else 'PASS'};"
          f" manuscripts={count}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
