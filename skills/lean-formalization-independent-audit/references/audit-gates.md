# Common Lean 4 Audit Failure Modes & Negative-Control Checklist

The examples below concern Track A’s internal checks, not a substitute for Track B’s comparison with the original problem. Report track, gate where applicable, declaration, criterion, evidence, coverage and verdict (`NOT_RUN` if unexecuted). Keep mutation tests in the isolated copy.

The controller links each criterion in the original run manifest and acceptance record to the obligation, applicable Spec version, run ID, distinct `dispatch_id`, relevant source/dependency/toolchain and environment fingerprints, and evidence with coverage. Stale results never authorize writes or advancement. Reuse accepted evidence only after recording integrity and unchanged relevant fingerprints and criteria. No unrelated reruns, cross-version patchwork or waiver of required independent checks; assess previously unaccepted artifacts against current criteria.

For late counterexamples check the exact step or claim under current hypotheses. Archive inapplicable cases, mark uncertain ones pending and reopen only the refuted step and affected dependents. A broken argument need not refute its conclusion. If the target or core premise fails, stop that item and refer it to the user.

## High-Value Failure Modes to Check Explicitly
1. **Unused / Redundant Hypotheses (`B1` class)**: A hypothesis only generates a dead local `have`, or proves something already implied by a stronger hypothesis. Test in `/tmp` by prefixing the binder with `_` and recompiling with `-DwarningAsError=true`.
2. **Dead Witness Calls & Trivial `t = 0` Readbacks (`B2` class)**: A concrete witness calls an existence theorem via `obtain` and discards the output, or applies parabolic comparison only at `t = 0` (repeating the initial condition). Test by deleting the `obtain` block in `/tmp` and checking whether the theorem still compiles.
3. **False Single-Axis Counterexamples (`B3` class)**: A purported sharpness counterexample violates *two* hypotheses instead of just the target one (e.g., failing minimum/separation assumptions when claiming to refute `c >= 0`). Verify every retained hypothesis holds on the exact counterexample domain.
4. **Incomplete Consumer Coverage (`B-02` class)**: `_check.lean` projects only `h.1` or `h.2.1` of a multi-part theorem, leaving key quantitative branches untested. Test by replacing an unconsumed conjunct with `True` in `/tmp` and confirming `_check.lean` fails to compile.
5. **Conflated Axiom Histograms (`N-04` class)**: Printing `78/0/0/0` (declarations using 3/2/1/0 standard axioms) and mislabeling the trailing zeros as `sorryAx = 0 / non-standard = 0 / unresolved = 0`. Always report histogram counts and violation counts on separate fields.
6. **Reversed-Range Bug in `range_within_parent` (`N1` class)**: Checking `parent_start <= start and end <= parent_end` without `start <= end` and `parent_start <= parent_end` lets inverted ranges pass.
7. **Per-Module Auxiliary Count Drift (`C1` class)**: Package totals match while per-module `priv / pubR / pubNoR` splits in `README.md` disagree with disk metadata. Always cross-check per module, never sums alone.
8. **Overclaimed Regularity / Uniformity**: Describing designated-derivative interfaces (`HasDerivAt` / `HasDerivWithinAt`) as Mathlib `ContDiff ℝ 2`, box-uniqueness as global uniqueness, or fixed-parameter bounds as `ε → 0⁺` uniform bounds.

## Recommended Negative-Control Suite Categories
- Package root / stray files / symlinks / FIFOs / `__pycache__` / `.pyc` rejection;
- Upstream manifest & archive ledger single-byte tampering;
- Forbidden prefix & leakage-symbol injection into production modules;
- `A-01` / `A-01-Origin` / `A-N1` (`protected` injection, `theorem → opaque`, unregistered auxiliary, inverted range);
- `Meta.isDefEq` signature weakening (`P ∨ True`) & `collectBinderPathFlags` (`forallE` flip, `lam` flip, domain-vs-body `.Fd`/`.Fb` path shift);
- Track A, Gate A real-parser AST forbidden attributes (`@[init]`, `@[extern]`, `@[implemented_by]`) & `set_option` whitelist violation.
