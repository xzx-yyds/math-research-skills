#!/usr/bin/env python3
"""Validate all skills in math-research-skills: frontmatter, relative links, and sanitization."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"

SENSITIVE_PAT = re.compile(
    r"/Users/apple|咕咕嘎嘎|bot-4|Rethlas|Pulse|dsv4-bridge|Kimi|Qwen|"
    r"合作办公|工作台|Сюн|Чжусюань|lean形式化证明|Диплом|book-to-skill-runs"
)
LINK_PAT = re.compile(r"(?<![A-Za-z0-9_\\])\[[^\]\n]+\]\(([^)\s]+)\)")


def check_frontmatter(skill_md: Path) -> list[str]:
    errs: list[str] = []
    text = skill_md.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return [f"{skill_md}: missing YAML frontmatter start"]
    end = text.find("\n---\n", 4)
    if end == -1:
        return [f"{skill_md}: missing YAML frontmatter end"]
    fm = text[4:end]
    m_name = re.search(r"^name:\s*['\"]?([a-z0-9-]+)['\"]?\s*$", fm, re.M)
    if not m_name:
        errs.append(f"{skill_md}: missing or invalid 'name' field")
    elif m_name.group(1) != skill_md.parent.name:
        errs.append(f"{skill_md}: frontmatter name '{m_name.group(1)}' != dir '{skill_md.parent.name}'")
    if not re.search(r"^description:\s*\S+", fm, re.M):
        errs.append(f"{skill_md}: missing 'description' field")
    return errs


def main() -> int:
    errors: list[str] = []
    skill_dirs = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir())
    if not skill_dirs:
        print("ERROR: no skills found")
        return 1

    for sd in skill_dirs:
        sm = sd / "SKILL.md"
        if not sm.exists():
            errors.append(f"Missing SKILL.md in {sd.relative_to(ROOT)}")
        else:
            errors.extend(check_frontmatter(sm))

    link_count = 0
    for f in sorted(ROOT.rglob("*")):
        if not f.is_file() or ".git" in f.parts:
            continue
        if f.resolve() == Path(__file__).resolve():
            continue
        text = f.read_text(encoding="utf-8", errors="replace")
        for m in SENSITIVE_PAT.finditer(text):
            line_no = text.count("\n", 0, m.start()) + 1
            errors.append(f"SENSITIVE LEAK {f.relative_to(ROOT)}:{line_no}: matched '{m.group(0)}'")
        if f.suffix == ".md":
            for target in LINK_PAT.findall(text):
                if target.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                target_path = target.split("#", 1)[0]
                if not target_path:
                    continue
                link_count += 1
                resolved = (f.parent / target_path).resolve()
                if not resolved.exists():
                    errors.append(f"BROKEN LINK {f.relative_to(ROOT)} -> {target}")

    print(f"Skills checked: {len(skill_dirs)} ({', '.join(d.name for d in skill_dirs)})")
    print(f"Relative Markdown links checked: {link_count}")
    if errors:
        print(f"FAILED with {len(errors)} error(s):")
        for e in errors:
            print("  -", e)
        return 1
    print("PASS: 0 frontmatter errors, 0 broken links, 0 sensitive leaks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
