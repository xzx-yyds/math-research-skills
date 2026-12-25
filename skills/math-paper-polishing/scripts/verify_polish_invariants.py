#!/usr/bin/env python3
"""Verify mechanical invariants between a frozen baseline LaTeX manuscript and a polished copy.

Checks supported:
1. Optional SHA-256 baseline manifest verification and non-whitelisted file protection.
2. Exact preservation of displayed equation blocks, protected environments (bibliography,
   tabular, plus user-specified environments like defn), and structural command sequences
   (\\begin, \\end, \\label, \\input, \\include, \\cite).
3. Brace, display-math, inline-math, and optional bilingual macro balance checks.
4. Extraction of all inline-math ($...$) diffs for human review, plus unified diffs.
5. Optional LaTeX .log warning checks and PDF (pdftotext / pdffonts / CJK) checks.
"""

from __future__ import annotations

import argparse
import difflib
import hashlib
import re
import shutil
import subprocess
import sys
from pathlib import Path

DISPLAY_ENVS = (
    "equation",
    "equation*",
    "align",
    "align*",
    "gather",
    "gather*",
    "multline",
    "multline*",
    "flalign",
    "flalign*",
    "eqnarray",
    "eqnarray*",
)

DISPLAY_PATTERN = re.compile(
    r"\\\[.*?\\\]"
    r"|\$\$.*?\$\$"
    r"|\\begin\{(" + "|".join(re.escape(e) for e in DISPLAY_ENVS) + r")\}"
    r".*?\\end\{\1\}",
    re.S,
)

STRUCTURE_PATTERN = re.compile(
    r"\\(?:begin|end|label|input|include|cite(?:\[[^\]]*\])?)\{[^}]*\}"
)
LABEL_PATTERN = re.compile(r"\\label\{([^}]+)\}")
REF_PATTERN = re.compile(r"\\(?:eq|page)?ref\{([^}]+)\}")
LOG_ERROR_PATTERN = re.compile(
    r"Warning|Missing character|Overfull|Underfull|^!", re.M
)
CJK_PATTERN = re.compile(r"[\u4e00-\u9fff]")


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def strip_latex_comments(text: str) -> str:
    """Remove unescaped % comments while preserving line structure."""
    out: list[str] = []
    for line in text.splitlines(True):
        i = 0
        n = len(line)
        cut = n
        while i < n:
            ch = line[i]
            if ch == "\\":
                i += 2
                continue
            if ch == "%":
                cut = i
                break
            i += 1
        out.append(line[:cut] + ("\n" if cut < n and line.endswith("\n") else ""))
    return "".join(out)


def extract_env_blocks(text: str, env: str) -> list[str]:
    pat = re.compile(
        r"\\begin\{" + re.escape(env) + r"\}.*?\\end\{" + re.escape(env) + r"\}",
        re.S,
    )
    return pat.findall(text)


def extract_inline_math(text: str) -> list[str]:
    """Extract $...$ inline math spans while skipping comments, \\$, $$, and display blocks."""
    cleaned = strip_latex_comments(text)
    masked = DISPLAY_PATTERN.sub(" ", cleaned)
    spans: list[str] = []
    i = 0
    n = len(masked)
    while i < n:
        ch = masked[i]
        if ch == "\\":
            i += 2
            continue
        if ch == "$":
            if i + 1 < n and masked[i + 1] == "$":
                i += 2
                continue
            j = i + 1
            while j < n:
                if masked[j] == "\\":
                    j += 2
                    continue
                if masked[j] == "$":
                    spans.append(masked[i + 1 : j])
                    i = j + 1
                    break
                j += 1
            else:
                break
            continue
        i += 1
    return spans


def check_balance(text: str, bilingual_macro: str | None = None) -> list[str]:
    """Check {}, \\[/\\], inline $, and optional two-arg bilingual macro balance."""
    errors: list[str] = []
    cleaned = strip_latex_comments(text)
    n = len(cleaned)

    brace_depth = 0
    display_open = False
    inline_open = False
    i = 0
    while i < n:
        ch = cleaned[i]
        if ch == "\\":
            if i + 1 < n:
                nxt = cleaned[i + 1]
                if nxt == "\\":
                    i += 2
                    continue
                if nxt == "[":
                    if display_open:
                        errors.append(f"Nested '\\[' at offset {i}")
                    display_open = True
                    i += 2
                    continue
                if nxt == "]":
                    if not display_open:
                        errors.append(f"Unmatched '\\]' at offset {i}")
                    display_open = False
                    i += 2
                    continue
                if nxt in "{}$%":
                    i += 2
                    continue
            i += 1
            continue
        if ch == "{":
            brace_depth += 1
        elif ch == "}":
            brace_depth -= 1
            if brace_depth < 0:
                errors.append(f"Negative brace depth at offset {i}")
                brace_depth = 0
        elif ch == "$":
            if i + 1 < n and cleaned[i + 1] == "$":
                i += 2
                continue
            inline_open = not inline_open
        i += 1

    if brace_depth != 0:
        errors.append(f"Unbalanced braces (final depth {brace_depth})")
    if display_open:
        errors.append("Unclosed '\\[' display math delimiter")
    if inline_open:
        errors.append("Unclosed inline '$' math delimiter")

    if bilingual_macro:
        token = "\\" + bilingual_macro
        def_prefix = re.compile(
            r"\\(?:(?:re|provide)?newcommand\*?|DeclareRobustCommand\*?)\s*\{\s*$"
            r"|\\(?:g|e|x)?def\s*$"
            r"|\\let\s*$"
        )
        pos = 0
        while True:
            idx = cleaned.find(token, pos)
            if idx < 0:
                break
            after = idx + len(token)
            if after < n and cleaned[after].isalpha():
                pos = after
                continue
            if def_prefix.search(cleaned[max(0, idx - 40) : idx]):
                pos = after
                continue
            cur = after
            ok = True
            for arg_idx in (1, 2):
                while cur < n and cleaned[cur].isspace():
                    cur += 1
                if cur >= n or cleaned[cur] != "{":
                    errors.append(
                        f"{token} missing arg {arg_idx} opening brace at offset {idx}"
                    )
                    ok = False
                    break
                depth = 1
                cur += 1
                while cur < n and depth > 0:
                    if cleaned[cur] == "\\":
                        cur += 2
                        continue
                    if cleaned[cur] == "{":
                        depth += 1
                    elif cleaned[cur] == "}":
                        depth -= 1
                    cur += 1
                if depth != 0:
                    errors.append(
                        f"{token} unclosed arg {arg_idx} at offset {idx}"
                    )
                    ok = False
                    break
            pos = cur if ok else after

    return errors


def load_manifest(path: Path) -> list[tuple[str, str]]:
    entries: list[tuple[str, str]] = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        digest, rel = line.split(None, 1)
        rel = rel.lstrip("*")
        entries.append((digest, rel))
    return entries


def list_files(root: Path, ignore_dirs: set[str]) -> set[str]:
    found: set[str] = set()
    for p in root.rglob("*"):
        if not p.is_file():
            continue
        rel = p.relative_to(root)
        if any(part in ignore_dirs for part in rel.parts):
            continue
        found.add(rel.as_posix())
    return found


def check_pdf_file(pdf: Path, forbid_cjk: bool = False) -> list[str]:
    errors: list[str] = []
    if not pdf.is_file():
        return [f"PDF not found: {pdf}"]
    if shutil.which("pdftotext"):
        proc = subprocess.run(
            ["pdftotext", "-layout", str(pdf), "-"],
            capture_output=True,
            text=True,
            check=False,
        )
        if proc.returncode != 0:
            errors.append(f"pdftotext failed on {pdf}: {proc.stderr.strip()}")
        else:
            text = proc.stdout
            if "??" in text:
                errors.append(f"Unresolved '??' found in {pdf}")
            if "\ufffd" in text:
                errors.append(f"Replacement character U+FFFD found in {pdf}")
            pages = [p for p in text.split("\f") if p != ""]
            if not pages:
                errors.append(f"No readable pages extracted from {pdf}")
            for idx, page in enumerate(pages, 1):
                if len(page.strip()) < 50:
                    errors.append(
                        f"Page {idx} of {pdf} appears nearly empty ({len(page.strip())} chars)"
                    )
            if forbid_cjk and CJK_PATTERN.search(text):
                errors.append(f"CJK characters detected in English PDF {pdf}")
    else:
        errors.append("pdftotext not found in PATH")

    if shutil.which("pdffonts"):
        proc = subprocess.run(
            ["pdffonts", str(pdf)],
            capture_output=True,
            text=True,
            check=False,
        )
        if proc.returncode != 0:
            errors.append(f"pdffonts failed on {pdf}: {proc.stderr.strip()}")
        else:
            lines = proc.stdout.splitlines()
            if len(lines) < 3:
                errors.append(f"No fonts reported by pdffonts for {pdf}")
            else:
                header = lines[0]
                emb_col = header.find("emb")
                if emb_col < 0:
                    errors.append(f"Could not locate 'emb' column in pdffonts output for {pdf}")
                else:
                    for row in lines[2:]:
                        if not row.strip():
                            continue
                        tail = row[emb_col:].split()
                        chunk = tail[0] if tail else ""
                        if chunk != "yes":
                            errors.append(f"Non-embedded font in {pdf}: {row.strip()}")
    else:
        errors.append("pdffonts not found in PATH")
    return errors


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Verify mathematical & structural LaTeX invariants after language polishing."
    )
    ap.add_argument("--baseline", required=True, type=Path, help="Frozen pre-polish directory")
    ap.add_argument("--polished", required=True, type=Path, help="Post-polish directory")
    ap.add_argument(
        "--returned",
        type=Path,
        default=None,
        help="Optional untouched polisher return directory (checks baseline/returned/polished)",
    )
    ap.add_argument(
        "--manifest",
        type=Path,
        default=None,
        help="Optional SHA-256 manifest for baseline integrity & non-whitelist change detection",
    )
    ap.add_argument(
        "--allow-edit",
        nargs="*",
        default=None,
        help="Relative file paths permitted to change from baseline",
    )
    ap.add_argument(
        "--allow-extra-files",
        action="store_true",
        help="Do not fail when polished directory contains extra non-whitelisted files",
    )
    ap.add_argument(
        "--ignore-dir",
        nargs="*",
        default=["build", "evidence", ".git", "__pycache__"],
        help="Directory names to ignore when comparing file trees",
    )
    ap.add_argument(
        "--tex-files",
        nargs="*",
        default=None,
        help="Specific .tex relative paths to verify (default: shared *.tex at top level)",
    )
    ap.add_argument(
        "--protect-env",
        nargs="*",
        default=[],
        help="Extra LaTeX environments whose contents must remain byte-identical (e.g. defn hyp)",
    )
    ap.add_argument(
        "--allow-display-changes",
        action="store_true",
        help="Downgrade displayed-equation mismatches from error to warning",
    )
    ap.add_argument(
        "--bilingual-macro",
        default=None,
        help="Optional two-argument bilingual macro name (e.g. bi) to check for balance",
    )
    ap.add_argument("--diff-out", type=Path, default=None, help="Write baseline->polished diff")
    ap.add_argument(
        "--after-return-diff",
        type=Path,
        default=None,
        help="Write returned->polished diff (requires --returned)",
    )
    ap.add_argument(
        "--inline-out",
        type=Path,
        default=None,
        help="Write inline math ($...$) token diffs for human audit",
    )
    ap.add_argument("--check-log", nargs="*", type=Path, default=[], help="LaTeX .log files to audit")
    ap.add_argument("--check-pdf", nargs="*", type=Path, default=[], help="PDF files to audit")
    ap.add_argument(
        "--no-cjk-pdf",
        nargs="*",
        type=Path,
        default=[],
        help="English PDF files that must contain zero CJK characters",
    )
    args = ap.parse_args()

    errors: list[str] = []
    warnings: list[str] = []
    ignore_dirs = set(args.ignore_dir)
    allow_edit = set(args.allow_edit) if args.allow_edit is not None else None

    baseline: Path = args.baseline.resolve()
    polished: Path = args.polished.resolve()
    returned: Path | None = args.returned.resolve() if args.returned else None

    if not baseline.is_dir():
        print(f"ERROR: baseline directory not found: {baseline}", file=sys.stderr)
        return 1
    if not polished.is_dir():
        print(f"ERROR: polished directory not found: {polished}", file=sys.stderr)
        return 1

    # 1. Manifest & file-tree whitelist checks
    if args.manifest:
        entries = load_manifest(args.manifest)
        for digest, rel in entries:
            bpath = baseline / rel
            if not bpath.is_file():
                errors.append(f"Manifest file missing from baseline: {rel}")
                continue
            if sha256_file(bpath) != digest:
                errors.append(f"Baseline SHA-256 mismatch for {rel}")
            ppath = polished / rel
            if not ppath.is_file():
                if allow_edit is None or rel not in allow_edit:
                    errors.append(f"Manifest file missing from polished: {rel}")
                continue
            if ppath.is_symlink():
                errors.append(f"Unexpected symlink in polished copy: {rel}")
            if allow_edit is not None and rel not in allow_edit:
                if sha256_file(ppath) != digest:
                    errors.append(f"Non-whitelisted file modified in polished: {rel}")
        print(f"[manifest] checked {len(entries)} baseline entries.")
    elif allow_edit is not None:
        base_files = list_files(baseline, ignore_dirs)
        pol_files = list_files(polished, ignore_dirs)
        for rel in sorted(base_files & pol_files):
            if rel not in allow_edit and sha256_file(baseline / rel) != sha256_file(polished / rel):
                errors.append(f"Non-whitelisted file modified in polished: {rel}")
        missing = sorted((base_files - pol_files) - allow_edit)
        for rel in missing:
            errors.append(f"Baseline file missing from polished: {rel}")
        if not args.allow_extra_files:
            extra = sorted((pol_files - base_files) - allow_edit)
            for rel in extra:
                errors.append(f"Unexpected new file in polished: {rel}")

    # 2. Select .tex files
    if args.tex_files:
        tex_rels = list(args.tex_files)
    else:
        b_tex = {p.name for p in baseline.glob("*.tex")}
        p_tex = {p.name for p in polished.glob("*.tex")}
        tex_rels = sorted(b_tex & p_tex)
    if not tex_rels:
        errors.append("No shared .tex files found to compare.")

    protected_envs = ["thebibliography", "tabular"] + [
        e for e in args.protect_env if e not in ("thebibliography", "tabular")
    ]

    total_displays = 0
    all_labels_polished: set[str] = set()
    all_refs_polished: list[tuple[str, str]] = []
    unified_diff_lines: list[str] = []
    after_return_lines: list[str] = []
    inline_delta_lines: list[str] = []
    ref_changes_info: list[str] = []

    for rel in tex_rels:
        bpath = baseline / rel
        ppath = polished / rel
        if not bpath.is_file() or not ppath.is_file():
            errors.append(f"Missing .tex file for comparison: {rel}")
            continue
        btext = bpath.read_text(encoding="utf-8")
        ptext = ppath.read_text(encoding="utf-8")
        rtext: str | None = None
        if returned is not None and (returned / rel).is_file():
            rtext = (returned / rel).read_text(encoding="utf-8")

        # Display equations
        b_disp_raw = [m.group(0) for m in DISPLAY_PATTERN.finditer(btext)]
        p_disp_raw = [m.group(0) for m in DISPLAY_PATTERN.finditer(ptext)]
        total_displays += len(p_disp_raw)
        if b_disp_raw != p_disp_raw:
            msg = (
                f"Displayed equations differ in {rel} "
                f"(baseline {len(b_disp_raw)} vs polished {len(p_disp_raw)})"
            )
            if args.allow_display_changes:
                warnings.append(msg)
            else:
                errors.append(msg)
        if rtext is not None:
            r_disp_raw = [m.group(0) for m in DISPLAY_PATTERN.finditer(rtext)]
            if r_disp_raw != p_disp_raw:
                msg = f"Displayed equations differ between returned and polished in {rel}"
                (warnings if args.allow_display_changes else errors).append(msg)

        # Protected environments
        for env in protected_envs:
            b_env = extract_env_blocks(btext, env)
            p_env = extract_env_blocks(ptext, env)
            if b_env != p_env:
                errors.append(f"Protected environment '{env}' changed in {rel}")
            if rtext is not None and extract_env_blocks(rtext, env) != p_env:
                errors.append(f"Protected environment '{env}' differs (returned vs polished) in {rel}")

        # Structure sequence
        b_struct = STRUCTURE_PATTERN.findall(btext)
        p_struct = STRUCTURE_PATTERN.findall(ptext)
        if b_struct != p_struct:
            errors.append(
                f"Structural LaTeX sequence (begin/end/label/input/cite) changed in {rel}"
            )
        if rtext is not None and STRUCTURE_PATTERN.findall(rtext) != p_struct:
            errors.append(
                f"Structural LaTeX sequence differs (returned vs polished) in {rel}"
            )

        # Labels & refs
        all_labels_polished.update(LABEL_PATTERN.findall(ptext))
        b_refs = REF_PATTERN.findall(btext)
        p_refs = REF_PATTERN.findall(ptext)
        for target in p_refs:
            all_refs_polished.append((rel, target))
        if b_refs != p_refs:
            ref_changes_info.append(
                f"{rel}: refs {len(b_refs)} -> {len(p_refs)}"
            )

        # Balance checks on polished (and returned if present)
        for bal_err in check_balance(ptext, args.bilingual_macro):
            errors.append(f"{rel} (polished): {bal_err}")
        if rtext is not None:
            for bal_err in check_balance(rtext, args.bilingual_macro):
                errors.append(f"{rel} (returned): {bal_err}")

        # Diffs
        unified_diff_lines.extend(
            difflib.unified_diff(
                btext.splitlines(True),
                ptext.splitlines(True),
                fromfile=f"baseline/{rel}",
                tofile=f"polished/{rel}",
            )
        )
        if rtext is not None:
            after_return_lines.extend(
                difflib.unified_diff(
                    rtext.splitlines(True),
                    ptext.splitlines(True),
                    fromfile=f"returned/{rel}",
                    tofile=f"polished/{rel}",
                )
            )

        # Inline math token diff
        b_inline = extract_inline_math(btext)
        p_inline = extract_inline_math(ptext)
        for line in difflib.ndiff(b_inline, p_inline):
            if line[:1] in ("+", "-"):
                inline_delta_lines.append(f"{rel} {line}\n")

    # Verify all cross-references resolve to existing labels across the checked .tex set
    for rel, target in all_refs_polished:
        if target not in all_labels_polished:
            warnings.append(
                f"Reference target '{target}' in {rel} not found among checked .tex labels"
            )

    # 3. Write outputs if requested
    if args.diff_out:
        args.diff_out.parent.mkdir(parents=True, exist_ok=True)
        args.diff_out.write_text("".join(unified_diff_lines), encoding="utf-8")
    if args.after_return_diff and returned is not None:
        args.after_return_diff.parent.mkdir(parents=True, exist_ok=True)
        args.after_return_diff.write_text("".join(after_return_lines), encoding="utf-8")
    if args.inline_out:
        args.inline_out.parent.mkdir(parents=True, exist_ok=True)
        args.inline_out.write_text("".join(inline_delta_lines), encoding="utf-8")

    # 4. Check LaTeX logs
    for log_path in args.check_log:
        if not log_path.is_file():
            errors.append(f"Log file not found: {log_path}")
            continue
        log_text = log_path.read_text(encoding="utf-8", errors="replace")
        matches = LOG_ERROR_PATTERN.findall(log_text)
        if matches:
            errors.append(
                f"Build log {log_path} has {len(matches)} warning/error token(s): "
                + ", ".join(sorted(set(matches)))
            )

    # 5. Check PDFs
    no_cjk_set = {p.resolve() for p in args.no_cjk_pdf}
    pdf_targets: list[Path] = []
    seen_pdfs: set[Path] = set()
    for p in list(args.check_pdf) + list(args.no_cjk_pdf):
        rp = p.resolve()
        if rp not in seen_pdfs:
            seen_pdfs.add(rp)
            pdf_targets.append(p)
    for pdf in pdf_targets:
        errors.extend(check_pdf_file(pdf, forbid_cjk=pdf.resolve() in no_cjk_set))

    # Summary
    print(
        f"[tex] checked {len(tex_rels)} file(s); {total_displays} displayed block(s); "
        f"{len(all_labels_polished)} label(s); {len(inline_delta_lines)} inline-math diff line(s); "
        f"protected envs: {', '.join(protected_envs)}."
    )
    if ref_changes_info:
        print("[info] cross-reference count shifts (in-place disambiguation): " + "; ".join(ref_changes_info))
    for w in warnings:
        print(f"WARNING: {w}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        print(f"FAILED with {len(errors)} error(s).", file=sys.stderr)
        return 1
    print("OK: all polish invariants passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
