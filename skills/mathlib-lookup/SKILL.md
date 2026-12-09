---
name: mathlib-lookup
description: >-
  Five-step lemma discovery workflow for Lean 4 / Mathlib 4 projects (local project grep, local Mathlib source grep, Loogle, LeanSearch, and exact?/apply? with mandatory #check verification).
  Use before re-proving a lemma that may already exist in Mathlib or the current project, or when checking exact imports, naming patterns, and implicit arguments.
---

# Lean 4 / Mathlib 4 Five-Step Lemma Lookup

**Core Principle**: Search before proving. Re-proving an existing Mathlib lemma costs far more than looking it up—yet never trust a search hit by name alone; always verify the exact signature with `#check`.

---

## 1. Five-Step Lookup Ladder (Cheapest to Costliest)

Set `$PROJECT_ROOT` to your Lean repository and `$MATHLIB_SRC` to your pinned `.lake/packages/mathlib/Mathlib` directory.

### Step 1 — Project-Local Grep (Fastest & Directly Reusable)
```bash
rg -n "keyword" "$PROJECT_ROOT" --glob '*.lean' | head
rg -rn "theorem .*tendsto.*atTop" "$PROJECT_ROOT" --glob '*.lean' | head
```

### Step 2 — Local Mathlib Source Grep (Best When Name Pattern Is Known)
```bash
rg -n "theorem (summable|tendsto)_" "$MATHLIB_SRC/Topology" --glob '*.lean' | head
rg -n "lemma .*hasDerivAt.*mul" "$MATHLIB_SRC/Analysis" --glob '*.lean' | head
rg -n "ContinuousOn.*sub" "$MATHLIB_SRC/Topology/Algebra" --glob '*.lean' | head
```
Common Mathlib suffix patterns: `_iff`, `_of_`, `_le_`, `_mono`, `_add`, `_mul`, `_const_mul`, `_tendsto`, `_atTop`, `_within`, `_On` (`ContinuousOn`, `ContDiffOn`, `HasDerivWithinAt`).

### Step 3 — Loogle (Search by Statement Shape, Not Name)
Use your local Lean MCP `loogle` tool or `https://loogle.lean-lang.org/`:
```text
ContinuousOn _ _ ∧ ContinuousOn _ _ → ContinuousOn (_ + _) _
```

### Step 4 — LeanSearch (Natural-Language Query)
Use LeanSearch (`https://leansearch.net/` or MCP search) when unsure of both name and exact type signature:
```text
"sum of two continuous functions is continuous"
```

### Step 5 — Let Lean Find It in a Scratch File (Never Pollute Archived Blocks)
```lean
import Mathlib

example (f g : ℝ → ℝ) (hf : Continuous f) (hg : Continuous g) : Continuous (f + g) := by
  exact?   -- or apply? / simp? / rw?

#check Continuous.add
#print Continuous.add
```
If your environment provides Lean MCP tools (`lean_goal`, `lean_diagnostic_messages`, `lean_run_code`, `lean_multi_attempt`, `lean_hammer_premise`), use them on scratch prototypes to iterate faster than full-file recompiles.

---

## 2. Verification & Recording Discipline

- **Mandatory `#check`**: Always verify the exact signature, universe parameters, and typeclass arguments in your pinned Mathlib version (names change across versions; never rely on memory).
- **Watch Hidden Hypotheses**: Check `[MeasurableSpace]`, `Fact (0 < t)`, `NeZero`, `open scoped NNReal` / `Topology`, `∀ᶠ` filters, and `Set.Ioo` vs. `Set.Icc` boundary distinctions.
- **Record Non-Existence Honestly**: When Mathlib genuinely lacks an a priori PDE/ODE estimate or existence theorem, record it as an explicit open obligation—do not claim something is unformalizable merely because no single Mathlib lemma matches.

## 3. Hard Don'ts
- Never run `lake update`, `lake clean`, or rebuild all of Mathlib to look up a lemma.
- Never alter a paper's theorem statement or silently add stronger assumptions just to fit an existing Mathlib lemma.
- Never assume visibility without `#check` in the actual target import chain.
