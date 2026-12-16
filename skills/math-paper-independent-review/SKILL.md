---
name: math-paper-independent-review
description: >-
  Streamlined 4-stage independent mathematical paper review: parallel zero-spoiler blind audit, anti-anchored source arbitration, post-revision blind verification, and mandatory empirical terminology-citation and anti-defensive-prose sealing (Stages 0-4).
  Never presets default models or review rounds; asks the user every time before starting.
---

# Independent Mathematical Paper Review & Sealing Protocol (Stages 0–4)

> **Mandatory Pre-Start Gate**: Never hardcode default models, reasoning levels, or round counts (`N`). Confirm Stage 0 with the user before launching any worker.

---

## Stage 0: Pre-Start Confirmation Gate

Confirm all three items with the user (do not launch until answered):

1. **Scope, Originals & Standard Operating Bundle (Explicit Confirmation Required—No Silent Authorization)**:
   - Manuscript PDF/source path(s), initial problem/goal + writing-requirements file(s) (sole authorized scope reference), frozen read-only originals (`shasum -a 256` verified after every edit), sibling revision directory, and start/end stages (default Stages 1–4; standalone Stage 4 runs yield only a terminology/prose report unless backed by an accepted Stage 1–3 record for the exact same manuscript hash).
   - **Standard operating bundle (user explicitly approves or overrides once)**: one fresh isolated window per Stage 3 round; `Arb` also runs Stage 4A; blind windows strictly read-only/no-network, `Arb` read-only on `.tex`/local primary sources, Stage 4A limited to literature lookup, `W` limited to sibling revision dir; raw experimental files require per-item path + hash approval; no fixed back-and-forth rounds, `R3` requested only on dispute.
2. **Review Depth & Rounds (Never Preset)**:
   - Stage 1 mode: parallel heterogeneous dual blind review (`R1 || R2`, recommended) or single blind review (explicitly labeled lightweight, not equivalent to heterogeneous dual review).
   - Stage 3 post-revision blind rounds `N` and early-exit preference when all exit criteria hold at `k < N`.
3. **Three-Slot Model & Effort Selection (Ask Every Slot)**:

| Role Slot | Assignments to Confirm | Model / Effort (Ask User) |
|---|---|---|
| **Blind Reviewers (`R1` / `R2` / 3A)** | Specify `R1` and `R2` separately if dual; Stage 3 fresh windows may share one specified config across rounds or vary | `[Ask user]` |
| **Source Arbitrator (`Arb`)** | Stage 1B/3B arbitrator (specify a separate 4A model if overriding the standard bundle) | `[Ask user]` |
| **Sole Revision Writer (`W`)** | Sole writer for Stage 2 edits, Stage 3 fixes, Stage 4B cleanup, and builds | `[Ask user]` |

- **On-Demand Third Arbitrator (`R3`)**: Skipped by default; ask the user for a third heterogeneous model only if Stage 1B leaves an unresolved substantive dispute.
- **Permissions & Prover Policy**: This skill grants no tool or file permissions. Follow stricter local policy, including any mandatory external prover route for substantial new proofs (with cross-phase attempt caps). Confirm prover configuration where required by local policy; stop and report if required access is unavailable.

---

## Global Invariants

1. **Immutable Originals**: Never overwrite original `.tex`/`.bib`/PDF/plan files. Edit only in a sibling revision directory and verify every frozen original with `shasum -a 256` after every edit.
2. **Zero-Spoiler Isolation** (`R1`, `R2`, on-demand `R3` first pass, and every Stage 3 blind window):
   - Exclude author/drafting/pre-draft dual-loop (`A`/`B`) and memory-inheriting sessions. Verify actual inputs, injected memory, and tool visibility before launch and log the check outside the blind context; a new window alone does not prove isolation. Stop and report if isolation fails or leaks occur.
   - Keep `R1` and `R2` mutually invisible and seal each report independently. Supply blind windows **only** with initial goals/writing requirements and the current PDF (Stage 3 may include approved spoiler-free public errata). Never follow in-document pointers to extra project files; supply minimal approved `.tex` lines only for ambiguous formula extraction.
   - **Forbidden for blind windows**: prior drafts, prior reviews/rebuttals, change logs, `Spec`/`Receipt`, `runs/`, `handoff`, `proof_obligations`, `archive/`, author self-evaluations, answers, risk hints, or filled checklists. Pre-draft dual-loop sign-off never substitutes for blind review.
   - Keep review windows read-only; place `pdftotext` extracts and verification scripts in isolated temp storage; never read binary PDFs with raw text readers.
3. **Eight Core Mathematical Review Criteria**:
   1. Verify scope fidelity against initial goals (no overclaiming, silent shrinking, or bait-and-switch).
   2. Never presume author claims are true.
   3. Verify hypothesis sufficiency for every theorem, proposition, and lemma.
   4. Check function spaces, regularity, a priori estimates, compactness, limit passages, and quantifier order step by step.
   5. Verify hypotheses of every cited external theorem.
   6. Actively test counterexamples and extreme/degenerate regimes (for small-parameter problems, use only the authorized [blank singular perturbation checklist](../singular-perturbation-checklist/SKILL.md)).
   7. Mark unverifiable external theorem numbers/constants/hypotheses explicitly as **UNVERIFIED**—never reconstruct silently to endorse a proof.
   8. Reject self-coined jargon, over-compressed noun stacks, and process-trace prose.
4. **Substantial New Proofs Gate**:
   - Local notation/quantifier clarifications, typos, or non-substantive reordering bypass the external prover gate only when genuinely non-substantive (document why per item).
   - Freeze any new theorem, key lemma, or substantial repair and route it through the approved proof/verification workflow; archive raw outputs read-only. Before insertion, `W` independently rechecks every step without altering proof substance (writer-side check, not blind review).
   - Enforce cross-phase attempt caps per theorem ledger (initial submission plus at most one targeted mathematical repair; new windows/IDs never reset caps); refer exhausted items to the user.
5. **Empirical Domain Terminology & Anti-Defensive Prose**:
   - Back every retained mathematical term—per sense—with a verifiable primary-literature location and matching usage (local original or live search: author, year, venue, DOI/arXiv or page; never fabricate citations). A missing search hit does not prove coinage: mark unverified or describe the mathematical object, condition, or operation directly without swapping in another coined term. Attach the English original on first occurrence where translated conventions vary.
   - Strip defensive filler, process traces, and self-praise (Table 3A) while **strictly preserving** mathematical boundaries, scope limits, and counterexample hypotheses (Table 3B); in mixed sentences, remove only the 3A clause with **Table 3B taking precedence**. Keep proofs concise, formula-rich, objective, and free of gratuitous new symbols.

---

## Workflow Overview (Stages 1–4)

```mermaid
flowchart TD
    S0["Stage 0: Freeze originals & confirm N + per-slot models"] --> S1A["Stage 1A (R1 || R2): Parallel blind review (sealed separately)"]
    S1A --> S1B["Stage 1B (Arb): Pre-disclosure key-step list -> ruling & gap recheck (full pre-check if single review)"]
    S1B --> S1C["Stage 1C (On-demand R3): Blind first-pass seal -> targeted dispute review"]
    S1C --> Gate1["User Gate 1: Approve Revision Order"]
    Gate1 --> S2["Stage 2 (W): Sibling-dir revision + prover gate + 0-warning build + SHA-256"]
    S2 --> S3["Stage 3 (N rounds): Fresh 3A blind check -> 3B resolve UNVERIFIED/rebut/fix -> strict exit gate"]
    S3 --> S4["Stage 4 (Mandatory seal): 4A literature terms & Tables 3A/3B -> User Gate 2 -> 4B cleanup, regex+semantic verify & Seal"]
```

Read [references/review-phases.md](./references/review-phases.md) for stage procedures, strict exit/merge rules, incremental rechecks, and the Final Seal Checklist.
