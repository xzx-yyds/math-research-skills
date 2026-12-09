---
name: lean-formalization-independent-audit
description: >-
  Zero-context, read-only, cross-model independent audit protocol for Lean 4 formalization packages (Gates A, B, and C + strategic/counterexample review).
  Use when certifying Lean 4 theorem packages before permanent freezing, auditing axiom/dependency isolation, verifying Meta.isDefEq and BinderInfo locks, or running isolated cold-recompilation and independent consumer probes.
  Always asks the user to choose exact models and reasoning efforts before launching audit tracks.
---

# Independent Lean 4 Formalization Audit Protocol (Gates A / B / C)

Use this skill to perform **strictly read-only, zero-generation-context independent certification** of Lean 4 formalization packages or milestones.

> **Core Principle**: The sole acceptance bar is **four hard gates + isolated cold recompilation + genuine semantic consumption**—never the author's claim that "it compiled".
> **Interactive Model Selection (Mandatory)**: Never hardcode audit models or reasoning levels. Before starting, ask the user to confirm the exact model and reasoning effort for Track A (code verification) and/or Track B (mathematical direction & counterexample audit), plus target package paths and baseline hashes.

---

## 0. Pre-Start Confirmation & Dual-Track Roles

Before launching any audit window, ask the user to confirm:
1. **Target package & frozen manifest**: repository root, candidate package directory, `final-files.sha256` (or `sources.sha256` / `products.sha256`), locked Lean toolchain path & SHA-256, and immutable baseline check command (e.g., `./verify.sh --immutable`).
2. **Audit track(s) & exact models** (chosen per run by the user):
   - **Track A — Independent Lean Code Audit (Gates A/B/C)**: Model = `[Ask user]`, Effort = `[Ask user]`. Strictly read-only, 0% generation context.
   - **Track B — Direction, Scope & Counterexample Audit**: Model = `[Ask user]`, Effort = `[Ask user]`. Checks theorem alignment against paper/contract, searches for vacuous assumptions, swapped quantifiers, or counterexamples; never substitutes for Track A compilation.
3. **Runtime Hygiene Rules**:
   - Strictly read-only on the target repository and toolchain; run all cold builds, mutation tests, and probes inside an exclusive `/tmp/audit-<tag>-XXXXXX/` directory and clean it completely upon exit.
   - Never run `lake update` or `lake clean`; use the locked `lean` binary directly with `-DwarningAsError=true`; run Python with `python3 -B` (`PYTHONDONTWRITEBYTECODE=1`).
   - Do not read external quota/credential files or silently swap models. If context approaches 90% or hits 2–3 consecutive 5-minute 502 errors, stop cleanly and hand off to a fresh window of the same approved configuration.

---

## 1. Track A — Standard Three-Gate Audit Checklist

Capture pre-audit and post-audit snapshots of the target repo (immutable check + SHA-256 of candidate ledgers) and assert **zero modification** to the original workspace.

### Gate A — Manifests, Source Policy, Isolation & Audit Script Hardening
1. **Ledger & Hash Integrity**: Recompute SHA-256 for every file in `sources.sha256`, `products.sha256`, `upstream_manifests.sha256`, and `final-files.sha256`; assert exact set equality (no extras, no duplicates, no stale hashes, clean `wip/`).
2. **Comment/String-Stripped Lexical & Real-Parser AST Scan**: Verify zero occurrences of forbidden constructs (`sorry`, `admit`, `axiom`, `sorryAx`, `unsafe`, `native_decide`, `implemented_by`, `extern`, `trustCompiler`, unauthorized `set_option`, unauthorized `protected`/`opaque`/`example`).
3. **Transitive Closure & Isolation**:
   - Verify direct imports match the declared module DAG (`lean --deps` / `ModuleData.imports`).
   - Verify the exact transitive `.olean` closure matches the locked frozen set with zero local shadowing and **zero hits** on forbidden isolated prefixes or target-specific leakage symbols.
4. **Structural Type & Binder Locks**:
   - Verify `Meta.isDefEq` + recursive path-level `BinderInfo` lock (covering both `forallE` and `lam` binders and AST domain/body paths) across all public declarations.
   - Verify bidirectional `A-01` / `A-01-Origin` / `A-N1` constant-inventory locks (public authors, private authors, compiler auxiliaries; `range_within_parent` enforces `start <= end`, `parent_start <= parent_end`, and inclusive containment).
   - Spot-check or replay adversarial negative controls (`P ∨ True` weakening, implicit↔explicit flips, `protected`/`opaque` injection, forbidden prefix injection).

### Gate B — Isolated `/tmp` Cold Recompilation, Axioms & Mathematical Substance
1. **Isolated Cold Compile**: Mirror sources and verified read-only upstream `.olean` trees into `/tmp/audit-.../` (**never add the candidate package's installed `olean/` to `LEAN_PATH`**). Compile all modules in topological order into an empty `out/` directory with `-DwarningAsError=true`.
   - Assert **exit 0, 0 errors, 0 warnings** for every module.
   - Compare rebuilt `.olean` SHA-256 byte-for-byte against installed `olean/*.olean`.
2. **Axiom Audit (Wrapped-Line Safe)**:
   - Parse every `#print axioms` report (joining multi-line wrapped outputs) and match 1-to-1 against source declarations + full on-disk `Lean.collectAxioms`.
   - Assert 100% fall strictly inside `{propext, Classical.choice, Quot.sound}` (`sorryAx = 0`, non-standard = 0, unresolved = 0). Report the `(3/2/1/0)` standard-axiom histogram separately from zero-violation metrics.
3. **Mathematical & Probe Substance**:
   - Audit production theorems for dead/unused hypotheses, tautological conclusions, vacuous/unsatisfiable premises, swapped quantifiers (`∀ ε ∃ C` vs `∃ C ∀ ε`), or discarded `obtain` witness calls.
   - Audit positive witnesses (non-trivial, non-tautological, exercising genuine PDE/ODE conclusions rather than trivial `t = 0` readbacks) and counterexamples (true single-axis violations preserving all other theorem hypotheses).
   - Verify the package's internal `_check` consumer covers **100% of leaf conjunct branches** (test with a real recompiled leaf-weakening negative control).

### Gate C — Independent External Consumer Probe & Documentation Fidelity
1. **Write & Compile `Audit<Pkg>.lean` in `/tmp`**:
   - Import only the rebuilt production modules (assert `_check` is NOT loaded; enable `set_option autoImplicit false`).
   - Independently consume public signatures, verify path-level binder locks, and instantiate at least one **fresh non-trivial concrete example** not present in the package's own probes.
   - Assert `Audit<Pkg>.lean` compiles with `-DwarningAsError=true` (`exit 0 / 0 error / 0 warning`) and standard 3 axioms only.
2. **Documentation & Provenance Fidelity**:
   - Check `README.md` and verification logs against actual source code: exact derivative/regularity interfaces, box vs. global uniqueness, fixed-parameter vs. uniform bounds, per-module constant counts, exact declaration line numbers, exact line numbers of any `warning_as_error=False` mutation exceptions, and zero overclaiming.

---

## 2. Verdicts & Report Format

Use one of three explicit verdicts:
- **`PASS`**: Gates A, B, and C all pass with zero blocking issues and accurate documentation.
- **`PASS_WITH_ALIGNMENT_NOTES`**: Mathematical core and Gates A/B/C pass; only minor non-blocking wording or alignment notes remain.
- **`REVISE_REQUIRED` (or `FAIL / BLOCKED`)**: Blocking defects found (unused/vacuous hypotheses, dead witness calls, invalid counterexamples, incomplete consumer coverage, hash/count/math-scope mismatches, or axiom/isolation failures). Must be fixed and re-audited before freezing.

Tag every statement by evidence level—**`[SOURCE]`** (directly read code/compile output), **`[RECORD]`** (archived log, not a substitute for recompilation), or **`[JUDGMENT]`** (mathematical/engineering assessment)—and archive the report alongside `Audit<Pkg>.lean` and `SHA256SUMS` outside the audited repository.

Read [references/audit-gates.md](./references/audit-gates.md) for common Lean 4 audit failure modes and negative-control checklists.
