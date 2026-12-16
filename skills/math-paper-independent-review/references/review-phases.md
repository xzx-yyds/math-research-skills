# Stage-by-Stage Execution Details (`math-paper-independent-review`)

Apply the [global invariants](../SKILL.md) across all stages. Log actual inputs, isolation checks, and exceptions outside blind contexts.

## Stage 1 — Parallel Blind Review & Anti-Anchored Source Arbitration

### 1A. Parallel Zero-Spoiler Blind Review (`R1 || R2`, Read-Only)
- Launch `R1` and `R2` in mutually invisible, isolated read-only windows and seal each report independently (single-reviewer mode is explicitly labeled lightweight, not equivalent to heterogeneous dual review).
- Audit: (1) coherence and non-circularity of initial goals and hypotheses; (2) scope drift (overclaiming, silent shrinking, theorem substitution); (3) step-by-step proof audit and counterexamples. Defer full literature terminology sweeps to Stage 4 (note obvious notation clashes briefly).
- Output: read-file manifest, isolation statement, and per-issue page/equation number, derivation or counterexample, and severity tier.

### 1B. Anti-Anchored Source Arbitration & 4-Tier Revision Order (`Arb`, Read-Only)
- **Pre-disclosure anti-anchoring**:
  - **Dual heterogeneous review (`R1 || R2`)**: Before seeing `R1`/`R2` reports, `Arb` reads the initial goals and `.tex` source solely to list the main theorems and their load-bearing dependency steps (without running a full third pass); after disclosure, `Arb` rules on all findings and **independently rechecks every listed step that both reviewers passed or omitted** (e.g., shared failure to distinguish $\varepsilon$-dependent vs. uniform constants).
  - **Lightweight single review (`R1` only)**: `Arb` must independently recheck and seal the key steps before seeing `R1`'s report.
- **Two-way peer ruling**: Reveal `R1`/`R2` reports alongside `.tex`, PDF, and local primary literature. Output an item-by-item ruling (`Upheld / Partially Upheld / Overturned`) with exact evidence locations (page/line/derivation/citation) and an explicit `RESIDUAL_DISPUTE: NONE / YES` flag. Filter false alarms (misread formulas, `pdftotext` font flattening such as `\mathcal R` vs `R`, isolation-induced citation false alarms) and add any missed gaps.
- **4-Tier Executable Revision Order** (tagging substantial-new-proof items):
  1. **Tier 1 (Mandatory Fixes)**: Hard mathematical errors, proof gaps, boundary errors (exact location, fix, acceptance test).
  2. **Tier 2A (High-Priority Notation / Citation / Wording Fixes)**.
  3. **Tier 2B (Optional Enhancements)**: Above the hard bar—**forbidden for `W` to expand into unilaterally**.
  4. **Tier 3 (Explicitly Preserved)**: Verified core arguments and genuine boundary statements.

### 1C. On-Demand Third-Party Review (`R3`, Conditional Only)
- **Trigger**: Invoke `R3` whenever a valid counterexample, load-bearing derivation gap, or scope conflict is not conclusively resolved by source text, primary literature, and derivation (`RESIDUAL_DISPUTE: YES`). Skip 1C otherwise and proceed to **User Gate 1**.
- **Procedure**: Do not show the dispute packet to `R3` before `R3` completes and seals its own blind first-pass review of the initial goals and PDF. After disclosure, `R3` evaluates the narrowed disputes (no voting or authority-based closure). Escalate any still-unresolved dispute verbatim to the user at User Gate 1.

---

## Stage 2 — Sibling-Directory Revision & Zero-Warning Build (`W`)
- Confirm prior writers and related processes have stopped and verify target hashes. Copy originals to a sibling revision directory; never edit frozen originals.
- Execute **only** user-approved Tier 1 and Tier 2A items; preserve Tier 3; treat the Revision Order as the sole spec (do not restart pre-draft loops).
- Apply the substantial-new-proof gate (respecting cross-phase caps) and document why non-triggered edits are non-substantive.
- Build with `latexmk` / project compiler: **0 Error, 0 Warning, 0 Undefined reference, 0 Overfull hbox** (plus project layout checks). Verify `pdftotext` has zero `??` / `[?]`, record revision diffs/hashes, and confirm all frozen originals match baseline `shasum -a 256`.

---

## Stage 3 — Post-Revision Zero-Spoiler Blind Verification Loop (`N` Rounds)

### 3A. Fresh Blind Verification (Read-Only)
- Each round `k / N`, open fresh clean read-only window(s) and reverify isolation. Supply only initial goals/writing requirements (+ approved spoiler-free public errata if any) and the revised PDF. Mark unverifiable external items explicitly as **UNVERIFIED**.

### 3B. Resolution, Rebuttal & Strict Exit / Merge Gate
- **Mandatory `UNVERIFIED` resolution**: Route every load-bearing `UNVERIFIED` citation, constant, or data point to `Arb` for primary-source verification. Missing evidence blocks exit—never treat `UNVERIFIED` as passed.
- **Strict fast-exit conditions (all five required)**: (1) boundary closure; (2) zero unresolved doubts; (3) all load-bearing citations and data verified; (4) revision diffs backed by evidence; (5) zero fatal errors and zero substantive proof gaps. Only when all five hold may round `k` skip editing (enter Stage 4 if `k = N`; follow the user's Stage 0 early-exit rule if `k < N`).
- **When defects or disputes arise**: `Arb` audits against `.tex`, revised PDF, and local primary sources (raw experimental scripts/data require per-item user approval with paths & hashes; never accept author `Spec`/`Receipt` as proof), classifying each item as `Upheld / Partial / Rebutted` and tagging prover-gate needs. After user approval, `W` applies minimal edits, rebuilds zero-warning, and re-verifies frozen original SHA-256s.
- **Strict re-verification gate (no automatic "obvious typo" exemption)**: A post-review edit may skip an additional Stage 3A pass **only** if `Arb` compares the before/after `.tex`, PDF, and every affected reference line-by-line and logs that the intended meaning is uniquely determined with **zero change to mathematical semantics or dependencies**. Any edit altering a **statement, quantifier, hypothesis, constant value or parameter dependence (e.g., $C$ vs. $C_\varepsilon$), inequality meaning, domain of validity, proof dependency, or whose equivalence is uncertain**—regardless of whether it is called a typo or exempt from the external prover gate—requires hash-bound impact rechecking and a fresh `3A` blind pass before entering Stage 4. If all `N` rounds are exhausted, halt and ask the user whether to authorize round `N + 1` (never auto-add rounds or fold into Stage 4B).

---

## Stage 4 — Mandatory Empirical Terminology Citations, Anti-Defensive Prose & Final Seal

Run once after mathematical proofs pass Stage 3. *(Standalone Stage 4 runs report only terminology/prose findings unless tied to an accepted Stage 1–3 record for the same manuscript hash.)*

### 4A. Read-Only Full-Manuscript Sweep (`Arb` or User-Designated Auditor)
- **Scope**: User-flagged terms plus title, abstract, all section headings, theorem/lemma/proposition statements, proofs, remarks, and conclusions.
- **Empirical Domain Terminology**: Verify every retained term **per sense** against local primary literature or live web search, logging exact source location and matching usage. Never fabricate citations and never reject genuinely standard terms just because they were queried:
  - Verified standard term → retain (attach English original on first occurrence if translated conventions vary).
  - No search hit → **do not automatically label as coined**: mark unverified/pending or rewrite directly in terms of mathematical objects, conditions, or operations (never replace one coined term with another).
  - Flag inconsistent spellings/translations, typos, and terms overloaded in incompatible senses.
- **Anti-Defensive Prose Split**:
  - **Table 3A (Delete / Rewrite)**: Pure defensive filler, process traces, and self-praise.
  - **Table 3B (Strictly Preserve)**: Substantive mathematical boundaries, assumption scopes, and counterexample hypotheses. In mixed sentences, remove only the 3A clause; **Table 3B takes precedence**.

### 4B. User Confirmation & Mechanical + Semantic Final Seal (`W`)
- Present 4A findings for user approval. **Strict merge limit**: Only non-mathematical edits verified by `Arb` before/after (with logged proof of unique original meaning and unchanged mathematical semantics/dependencies) may merge into this Stage 4B pass; any edit touching statements, quantifiers, hypotheses, constant values/dependencies, inequalities, domains, or proof dependencies (or with uncertain equivalence) must first clear a fresh Stage 3A blind pass.
- After `W` applies approved edits, run verification:
  1. Scan `.tex` and `pdftotext` PDF output with **regex variants** confirming approved coined/corrupted terms and Table 3A clauses hit **0 occurrences**;
  2. **Read every modified passage before/after** to verify semantic fidelity, **inline and display equations**, labels, and zero loss of Table 3B boundaries (zero regex hits do not prove boundaries survived);
  3. Confirm **0 Error / 0 Warning / 0 Undefined reference / 0 Overfull hbox** (checking lengthened headings/headers), embedded fonts, and zero `??` / `[?]`;
  4. Refresh delivery archive/manifest and confirm every frozen original matches baseline `shasum -a 256` byte-for-byte.

---

## Incremental Rechecks & Late Counterexamples

Bind each acceptance criterion in the run manifest to its obligation, Revision Order version, run ID and distinct `dispatch_id`, sub-object input/dependency/environment fingerprints, evidence, and coverage. Stale reports confer no write or advancement rights. Reuse accepted evidence only after verifying integrity and unchanged fingerprints/criteria; never mix incompatible versions or skip required blind rounds.

Test late counterexamples against current hypotheses and exact conclusion or proof step. Archive inapplicable cases, mark uncertain ones pending, and reopen only the refuted step and its affected dependents. A broken proof need not refute a theorem; if the goal or a core assumption is refuted, halt and escalate to the user.

---

## Final Seal Checklist

| Dimension | Pass Criterion |
|---|---|
| **Mathematical Rigor** | Completed Stage 1 blind audit/arbitration and user-confirmed Stage 3 blind rounds (meeting all 5 strict exit conditions with zero unverified mathematical edits), 0 fatal/substantive gaps; all new/repaired proofs independently step-checked and archived. |
| **Boundary & Citation Honesty** | Closed against initial goals; open problems disclosed; all load-bearing citations and retained terms backed per sense by verified primary sources; zero unresolved `UNVERIFIED`, zero fabricated citations. |
| **Domain Terminology & Anti-Defensive Hygiene** | Regex-variant `.tex`/PDF scan = 0 for coined/corrupted terms and Table 3A clauses; before/after semantic and inline/display formula check passed with 0 Table 3B boundaries lost; non-unique translations include English original on first use. |
| **Typesetting & Build** | 0 Error / 0 Warning / 0 Undefined reference / 0 Overfull hbox; 0 `??` / `[?]`. |
| **Original Immutability** | All frozen original sources, PDFs, and plans match baseline `shasum -a 256` byte-for-byte. |
