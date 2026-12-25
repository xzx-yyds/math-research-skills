#!/usr/bin/env python3
"""Safely normalize leading-zero-omitted decimals (e.g. .17 -> 0.17, -.02 -> -0.02) in LaTeX.

Protected spans skipped verbatim:
- % comments (respecting \\% and \\\\)
- thebibliography, verbatim, and lstlisting environments
- arguments of \\href, \\url, \\label, \\ref, \\eqref, \\pageref, \\cite, \\bibitem,
  \\input, \\include, \\includegraphics, \\texttt, and \\path

Defaults to --dry-run; pass --apply to modify files in place.
"""

from __future__ import annotations

import argparse
import difflib
import fnmatch
import re
import sys
from pathlib import Path

NAKED_DECIMAL = re.compile(r"(?<![0-9.])\.(?=[0-9])")

PROTECTED_ENVS = ("thebibliography", "verbatim", "lstlisting")

# Commands whose braced arguments (and optional [...] arguments) should be skipped.
# Value = number of mandatory {...} arguments to skip.
PROTECTED_CMDS: dict[str, int] = {
    "href": 2,
    "url": 1,
    "label": 1,
    "ref": 1,
    "eqref": 1,
    "pageref": 1,
    "cite": 1,
    "bibitem": 1,
    "input": 1,
    "include": 1,
    "includegraphics": 1,
    "texttt": 1,
    "path": 1,
}


def skip_delimited(text: str, pos: int, open_ch: str, close_ch: str) -> int:
    """Given text[pos] == open_ch, return index right after matching close_ch."""
    n = len(text)
    assert pos < n and text[pos] == open_ch
    depth = 1
    i = pos + 1
    while i < n and depth > 0:
        if text[i] == "\\":
            i += 2
            continue
        if text[i] == open_ch:
            depth += 1
        elif text[i] == close_ch:
            depth -= 1
        i += 1
    return i


def normalize_tex(text: str) -> tuple[str, int]:
    """Return (normalized_text, replacement_count) skipping protected LaTeX spans."""
    n = len(text)
    out: list[str] = []
    buf_start = 0
    total = 0
    i = 0

    def flush(end: int) -> None:
        nonlocal buf_start, total
        if end > buf_start:
            chunk = text[buf_start:end]
            replaced, cnt = NAKED_DECIMAL.subn("0.", chunk)
            out.append(replaced)
            total += cnt
        buf_start = end

    while i < n:
        ch = text[i]

        # Comment to end of line
        if ch == "%":
            flush(i)
            nl = text.find("\n", i)
            end = n if nl < 0 else nl + 1
            out.append(text[i:end])
            i = end
            buf_start = i
            continue

        if ch == "\\":
            # Escaped single non-alpha char (including \\, \%, \$, \{, \})
            if i + 1 < n and not text[i + 1].isalpha():
                i += 2
                continue

            # Control word \name
            j = i + 1
            while j < n and text[j].isalpha():
                j += 1
            cmd = text[i + 1 : j]

            # Protected environment \begin{env}...\end{env}
            if cmd == "begin" and j < n and text[j] == "{":
                env_end = skip_delimited(text, j, "{", "}")
                env_name = text[j + 1 : env_end - 1]
                if env_name in PROTECTED_ENVS:
                    flush(i)
                    close_tag = f"\\end{{{env_name}}}"
                    close_idx = text.find(close_tag, env_end)
                    end = n if close_idx < 0 else close_idx + len(close_tag)
                    out.append(text[i:end])
                    i = end
                    buf_start = i
                    continue

            # Protected command arguments
            if cmd in PROTECTED_CMDS:
                flush(i)
                cur = j
                # Skip optional [...] argument(s)
                while cur < n and text[cur] == "[":
                    cur = skip_delimited(text, cur, "[", "]")
                # Skip mandatory {...} arguments
                for _ in range(PROTECTED_CMDS[cmd]):
                    while cur < n and text[cur].isspace():
                        cur += 1
                    if cur < n and text[cur] == "{":
                        cur = skip_delimited(text, cur, "{", "}")
                out.append(text[i:cur])
                i = cur
                buf_start = i
                continue

            i = j
            continue

        i += 1

    flush(n)
    result = "".join(out)
    assert len(result) == len(text) + total
    # Re-verify no unprotected naked decimals remain
    recheck, remaining = normalize_tex_count_only(result)
    assert remaining == 0, f"Unexpected remaining naked decimals: {remaining}"
    return result, total


def normalize_tex_count_only(text: str) -> tuple[None, int]:
    """Dry count without recursing into assert."""
    n = len(text)
    total = 0
    buf_start = 0
    i = 0

    def count_chunk(end: int) -> None:
        nonlocal buf_start, total
        if end > buf_start:
            total += len(NAKED_DECIMAL.findall(text[buf_start:end]))
        buf_start = end

    while i < n:
        ch = text[i]
        if ch == "%":
            count_chunk(i)
            nl = text.find("\n", i)
            i = n if nl < 0 else nl + 1
            buf_start = i
            continue
        if ch == "\\":
            if i + 1 < n and not text[i + 1].isalpha():
                i += 2
                continue
            j = i + 1
            while j < n and text[j].isalpha():
                j += 1
            cmd = text[i + 1 : j]
            if cmd == "begin" and j < n and text[j] == "{":
                env_end = skip_delimited(text, j, "{", "}")
                env_name = text[j + 1 : env_end - 1]
                if env_name in PROTECTED_ENVS:
                    count_chunk(i)
                    close_tag = f"\\end{{{env_name}}}"
                    close_idx = text.find(close_tag, env_end)
                    i = n if close_idx < 0 else close_idx + len(close_tag)
                    buf_start = i
                    continue
            if cmd in PROTECTED_CMDS:
                count_chunk(i)
                cur = j
                while cur < n and text[cur] == "[":
                    cur = skip_delimited(text, cur, "[", "]")
                for _ in range(PROTECTED_CMDS[cmd]):
                    while cur < n and text[cur].isspace():
                        cur += 1
                    if cur < n and text[cur] == "{":
                        cur = skip_delimited(text, cur, "{", "}")
                i = cur
                buf_start = i
                continue
            i = j
            continue
        i += 1
    count_chunk(n)
    return None, total


def collect_tex_files(targets: list[Path], recursive: bool, excludes: list[str]) -> list[Path]:
    files: list[Path] = []
    seen: set[Path] = set()
    for target in targets:
        if target.is_file():
            candidates = [target]
        elif target.is_dir():
            candidates = sorted(target.rglob("*.tex") if recursive else target.glob("*.tex"))
        else:
            print(f"ERROR: path not found: {target}", file=sys.stderr)
            sys.exit(1)
        for p in candidates:
            rp = p.resolve()
            if rp in seen:
                continue
            if any(fnmatch.fnmatch(p.name, pat) or fnmatch.fnmatch(str(p), pat) for pat in excludes):
                continue
            seen.add(rp)
            files.append(p)
    return files


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Normalize leading-zero-omitted decimals (.17 -> 0.17) in LaTeX files."
    )
    ap.add_argument("targets", nargs="+", type=Path, help=".tex file(s) or directory(ies)")
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--dry-run", action="store_true", help="Preview changes only (default)")
    mode.add_argument("--apply", action="store_true", help="Write normalized files in place")
    ap.add_argument("--recursive", action="store_true", help="Search directories recursively")
    ap.add_argument(
        "--exclude",
        nargs="*",
        default=[],
        help="Filename or path glob patterns to skip",
    )
    ap.add_argument("--diff-out", type=Path, default=None, help="Write unified diff to file")
    ap.add_argument("--context", type=int, default=0, help="Unified diff context lines (default 0)")
    args = ap.parse_args()

    files = collect_tex_files(args.targets, args.recursive, args.exclude)
    if not files:
        print("No .tex files matched.", file=sys.stderr)
        return 1

    all_diff: list[str] = []
    grand_total = 0

    for path in files:
        src = path.read_text(encoding="utf-8")
        dst, count = normalize_tex(src)
        grand_total += count
        print(f"{path.name}: {count}")
        if count > 0:
            all_diff.extend(
                difflib.unified_diff(
                    src.splitlines(True),
                    dst.splitlines(True),
                    fromfile=f"before/{path.name}",
                    tofile=f"after/{path.name}",
                    n=args.context,
                )
            )
            if args.apply:
                path.write_text(dst, encoding="utf-8")

    if args.diff_out:
        args.diff_out.parent.mkdir(parents=True, exist_ok=True)
        args.diff_out.write_text("".join(all_diff), encoding="utf-8")

    mode_label = "APPLIED" if args.apply else "DRY-RUN"
    print(f"[{mode_label}] total replacements: {grand_total} across {len(files)} file(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
