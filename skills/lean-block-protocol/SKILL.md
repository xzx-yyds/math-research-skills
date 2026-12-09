---
name: lean-block-protocol
description: >-
  Immutable block-based Lean 4 proof engineering protocol (copy-append chains, four hard acceptance gates, four-piece evidence archive, manifest verification, and Lean 4/Mathlib pitfall handbook).
  Use whenever adding, finishing, or verifying a proof block in a Lean 4 formalization project, troubleshooting strict zero-warning gates, or designing archival proof evidence.
---

# Lean 4 Immutable Block-Based Proof Protocol

**Core Rule**: Acceptance means passing **all four hard gates**—never merely "it compiled". Keep project-specific paths in environment variables (`$PROJECT_ROOT`, `$LEAN_PROJECT`) and read the repository's `AGENTS.md` before modifying anything.

---

## 0. Toolchain Hygiene
- Pin a single Lean 4 + Mathlib toolchain (never run `lake update` or `lake clean` inside an active formalization chain).
- Run every formal verification build with `-DwarningAsError=true`.
- Keep research prototypes in temporary or WIP scratch files—never pollute archived proof blocks.

## 1. Seven Invariants

| Rule | Meaning |
|---|---|
| **Immutable Archive** | Accepted block `.lean` and `compile.log` files are strictly read-only; any edit creates a new block. |
| **Copy-Append Chain** | New block = **new directory** + full copy of predecessor `.lean` + new declarations appended at the end (no cross-block `import` drift). |
| **Four Hard Gates** | (1) `exit 0` & `0 error`; (2) zero `sorry`/`admit`/`axiom`/`unsafe`/`native_decide`/`implemented_by`/`extern`; (3) every `#print axioms` uses only `{propext, Classical.choice, Quot.sound}`; (4) **`0 warning`**. |
| **Four-Piece Evidence** | Every accepted block archives: `.lean` + `compile.log` + `acceptance_record.md` + `SHA256SUMS.txt`. |
| **No Silent Goal Weakening** | Never silently alter theorem hypotheses or conclusions; if a statement looks false or overly strong, prove an explicit counterexample or exact identity first and escalate. |
| **Honest Open Obligations** | Unproved steps stay explicit `Prop` fields or open obligations in the acceptance record—never substitute toy models, special cases, or uninstantiated assumptions for general theorems. |
| **Exact Scope Documentation** | State every assumption, derivative/regularity interface, and domain boundary explicitly in the block's acceptance record. |

## 2. Seven-Step Block Workflow

```bash
# 1) Start a new block directory by copying the predecessor file verbatim
# 2) Append new declarations inside the target namespace + explicit `#print axioms` for every new declaration
# 3) Prototype hard steps in a tiny scratch file first (fast feedback loop)
# 4) Cold-compile with strict zero-warning flag:
lean -DwarningAsError=true "$BLOCK_FILE"
# 5) Run the project's four-gate verifier & generate the four-piece archive (.lean, compile.log, record, SHA256SUMS)
# 6) Run immutable archive integrity check (`./verify.sh --immutable` or SHA-256 verification)
# 7) Update theorem index / handoff note and commit with a clear mathematical commit message
```

## 3. Common Lean 4 & Mathlib Pitfalls

**Syntax & Rewriting**
- `HasDerivAt.mul` function shapes and `Module ℝ ℝ` instance paths often break `simpa`/`convert`; prefer `deriv_mul` + explicit function equalities + `EventuallyEq.deriv_eq`.
- `deriv_add` / `iteratedDeriv_sub` on Pi functions or explicit lambdas do not always rewrite directly; use `deriv_fun_add` / `deriv_fun_sub`, explicit function equalities, or `convert!`.
- Local `let` bindings unfold via zeta/beta reduction in value positions; write `rw` targets in unfolded form.
- `Filter.𝓝` is notation, not a qualified name; `open scoped Topology` and write `𝓝`.
- Avoid reserved identifier `λ` (use `lam`); separate `|` and `*` (`|d| * |dx|`) so `|*` is not lexed as an operator.
- Use `noncomputable def` for data-valued interfaces/constructions (`theorem` rejects non-`Prop` types).

**Zero-Warning Gate Traps**
- Trailing `ring` / `dsimp` after `simp` / `field_simp` / `convert!` already closed the goal triggers warnings and fails Gate 4.
- Unused `simp` arguments and unused binders generate warnings—clean them before freezing.
- For polynomial `iteratedDeriv` coefficients, avoid `norm_num at h` (which can reduce equations to `True`); use `rw [iteratedDeriv_fun_pow_zero]; norm_num`.

**Archival Traps**
- Never overwrite an existing accepted block directory.
- Never omit `#print axioms` on new declarations—an unprinted declaration is unaudited.
- Verify visibility with `#check` inside the current chain rather than assuming earlier files are in scope.

## 4. Handling Proof Failures
1. Separate **mathematical failures** from **environment/toolchain failures**.
2. Never retry the exact same failing tactic three times; switch to an equivalent formulation (`convert!`, explicit function equality, helper lemma, `interval_cases`).
3. Keep failed prototype logs strictly separate from accepted archival logs.

## 5. Pre-Delivery Checklist
- [ ] Four-gate verifier PASS (raw output preserved)
- [ ] Every new declaration has `#print axioms` strictly within `{propext, Classical.choice, Quot.sound}`
- [ ] Four-piece archive complete (`.lean`, `compile.log`, acceptance record, `SHA256SUMS.txt`)
- [ ] Immutable archive verification passes (matched count increased, 0 violations)
- [ ] Handoff records exact proved claims, boundaries, and next priority
- [ ] Git commit message states the mathematical content
