# Phase-by-Phase Execution Details (`math-paper-independent-review`)

Apply the [isolation rules](../SKILL.md) to each blind pass, including `M2` and `M3` before disclosure. Record actual inputs, isolation checks and any exceptions outside the blind context. The controller keeps dispatch and acceptance records out of blind inputs.

## Phase 1 — Lead Independent Review (`M1`, Read-Only)
1. **Boundary & Goal Coherence**: Independently check whether the initial goals, model boundaries, and core assumptions are mathematically consistent and non-circular.
2. **Scope Drift Check**: Verify whether the manuscript overclaims, silently narrows conditions, or substitutes easier propositions.
3. **Critical Mathematical Audit**: Deconstruct every proof, search for counterexamples, and include a dedicated section checking new notation/terminology sources, coined jargon, and defensive filler.
4. **Output**: Structured report with read-file manifest, isolation statement, and per-issue page/equation number, derivation or counterexample, and severity tier.

## Phase 2 — Heterogeneous Arbitration (`M2`, Read-Only)
1. **Blind First Pass**: Read only the initial goal/requirements and current PDF; seal independent findings first.
2. **Peer Arbitration**: Reveal `M1`'s full report. Perform two-way verification without blind deference to `M1` or defense of the author:
   - Catch `M1` false alarms (misread equations, invalid counterexamples, out-of-scope demands);
   - Catch `M1` misses (real gaps in theorems `M1` passed).
3. **Output**: Sealed initial verdict + item-by-item ruling (`Upheld / Partially Upheld / Overturned`) + `M1` false-alarm list + `M1` miss list.

## Phase 3 — Cross-Examination Convergence (`M1 ↔ M2`, Read-Only)
- Return `M2`'s report to `M1` for source-checked rulings (`Accept / Maintain with decisive proof / Synthesize`).
- Repeat up to user-approved cap `K` rounds via `NEED_ROUND2: YES/NO`. Unresolved disputes at round `K` pass verbatim to Phase 4.

## Phase 4 — Third-Party Arbitration & Executable Revision Order (`M3 → M1`)
- **`M3` (Fresh Read-Only Window)**: Blind-read initial goal + current PDF and seal first-pass verdict; then reveal the Phase 3 convergence report to check for over-concessions (real defects wrongly dismissed), over-harshness, or shared blind spots.
- **`M1` Final Consolidation**: Output `RESIDUAL_DISPUTE: NONE / YES` and the **Executable Revision Order** strictly partitioned into four tiers:
  1. **Tier 1 (Mandatory Fixes)**: Hard mathematical errors, proof gaps, boundary errors (exact location, fix, acceptance test).
  2. **Tier 2A (High-Priority Notation / Citation / Wording Fixes)**.
  3. **Tier 2B (Optional Enhancements)**: Explicitly above the hard bar—**forbidden for `M4` to expand into unilaterally**.
  4. **Tier 3 (Explicitly Preserved)**: Verified core arguments and genuine boundary statements protected against accidental deletion.
- Escalate substantive unresolved disputes or goal/scope changes to the user before Phase 5.

## Phase 5 — Sibling-Directory Revision & Zero-Warning Build (`M4`)
- Copy originals to a sibling revision directory; never modify originals. Before switching writers, confirm the prior writer and related processes have stopped writing and verify the returned version and hashes of affected paths.
- Execute **only** Tier 1 and Tier 2A; respect Tier 3.
- Apply the substantial-new-proof gate (respecting cross-phase attempt caps; document why non-triggered edits are non-substantive).
- Compile with `latexmk` / project compiler: **0 Error, 0 Warning, 0 Undefined reference, 0 Overfull hbox**; verify `pdftotext` has zero `??` / `[?]`; verify `shasum -a 256` of every frozen original is unchanged.

## Phase 6 — Blind Verification Loop (`M5 → M6 → M4`, `N` User-Confirmed Rounds)
- **Step 6A (`M5`, Fresh Clean Read-Only Window)**: Recheck isolation each round. Read only initial goals/requirements (+ approved spoiler-free public errata if any) and the revised PDF. Output a 5-section verification report marking unverified external items explicitly.
- **Step 6B (`M6`, Read-Only Rebuttal)**: Audit `M5` against latest `.tex`, revised PDF, and local primary literature (access to raw experimental scripts/data requires explicit per-item user authorization with paths & hashes; never pass author `Spec`/`Receipt` as proof). Classify every point as `Upheld (must fix) / Partial (minimal tweak) / Rebutted (with source proof, font verification, or primary citation)` and tag whether substantial new proof gating applies.
- **Step 6C (`M4` Minimal Fix)**: Present `M5` + `M6` synthesis to the user; apply only user-approved minimal edits, rebuild zero-warning, and re-verify frozen original SHA-256s.
- **Exit Rule**: Require zero fatal/substantive gaps at `k = N` or at any user-approved early exit. If round `N` still uncovers fatal/substantive gaps, halt and ask the user whether to authorize round `N + 1`.

## Phase 7 — Empirical Terminology Citation & Anti-Filler Cleanup (`M7 → M4`)
- **Step 7A (`M7`, Read-Only)**: Audit both user-flagged terms and a full-manuscript sweep (titles, abstract, section headings, theorem statements, proofs, remarks, conclusions). Verify every retained math term against local primary literature or live web search (never fabricate citations; never discard genuinely standard terms). Produce two separate tables:
  - **Table 3A**: Pure defensive filler / process traces / self-praise (recommend deletion);
  - **Table 3B**: Substantive mathematical boundaries & assumption scopes (must preserve).
- **Step 7B (User Confirmation)**: Confirm scope and cross-paper terminology preferences.
- **Step 7C (`M4` Mechanical Zero-Residual Seal)**:
  1. Mechanically scan both `.tex` and `pdftotext` PDF output confirming all approved coined/corrupted terms and Table 3A filler hit **0 occurrences**;
  2. Verify display equations and labels did not drift;
  3. Confirm 0 Error / 0 Warning / 0 Undefined reference / 0 Overfull hbox, zero `??`/`[?]`, embedded fonts;
  4. Verify all frozen originals' `shasum -a 256` remain byte-identical.

## Incremental Rechecks

In the original run manifest and acceptance record, bind each criterion to its obligation, applicable Spec version, run ID and distinct `dispatch_id`, sub-object input/dependency/environment fingerprints, evidence and coverage. Stale reports confer no write or advancement rights. Reuse accepted evidence only after the controller records its integrity and unchanged relevant fingerprints and criteria; assess unaccepted artifacts under current criteria. Do not mix incompatible versions, rerun unrelated checks or skip required blind rounds.

Test late counterexamples against the current hypotheses and exact conclusion or proof step. Archive inapplicable cases and mark uncertain ones pending. Reopen only a refuted step and its affected dependents. A broken proof need not imply a false theorem. If the goal or a core assumption is refuted, stop that item and refer it to the user.

## Final Seal Checklist

| Dimension | Pass Criterion |
|---|---|
| **Mathematical Rigor** | Completed all user-confirmed `N` blind-review + debate rounds (or user-approved early exit), 0 fatal/substantive proof gaps; all new/repaired proofs independently step-checked and archived. |
| **Boundary & Citation Honesty** | Closed against initial goals; open problems disclosed honestly; all retained terms backed by verified literature; zero fabricated citations. |
| **Terminology & Prose Hygiene** | Mechanical scan = 0 for coined jargon, compressed compounds, typos, and pure defensive filler; uncertain translations include English original on first use; 0 substantive boundary sentences lost. |
| **Typesetting & Build** | 0 Error / 0 Warning / 0 Undefined reference / 0 Overfull hbox; 0 `??` / `[?]`. |
| **Original Immutability** | All frozen original sources, PDFs, and plans match baseline `shasum -a 256` byte-for-byte. |
