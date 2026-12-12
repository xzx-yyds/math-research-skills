---
name: math-paper-independent-review
description: >-
  Structured multi-phase independent mathematical paper review, cross-arbitration, blind-then-reveal verification, revision sealing, and empirical terminology/anti-filler audit (Phases 0-7).
  Use when auditing PDE, dynamical systems, or theoretical mathematics manuscripts before submission or revision sealing.
  Never presets default models or review round counts; always asks the user to choose exact models, reasoning efforts, and total verification rounds before starting.
---

# Independent Mathematical Paper Review & Sealing Protocol (Phases 0–7)

Use this skill for rigorous independent mathematical review, heterogeneous cross-arbitration, zero-spoiler blind verification, empirical literature terminology auditing, and immutable-manuscript revision sealing.

> **Mandatory Pre-Start Gate (Ask the User Every Time)**
> Never hardcode default models, reasoning levels, or round counts (`N`, `K`). Before launching any review or revision worker, ask the user to confirm all three blocks below.

---

## Phase 0: Mandatory Pre-Start Confirmation Gate

Confirm the following with the user before starting:

1. **Scope & Immutable Original Protection**:
   - Target workspace, manuscript PDF/source path(s), initial problem/goal & writing-requirements file(s).
   - Frozen read-only originals (never overwritten; verified via `shasum -a 256` after every revision) and sibling revision directory (e.g., `manuscript_revised/`).
   - Start/end phases (full Phases 1–7, Phase 6 blind-review loop only, or Phase 7 terminology/filler audit only).
2. **Verification Round Counts (Never Preset)**:
   - **Phase 6 main blind-review loop rounds `N`**: how many rounds of `Blind Review → Informed Debate → Minor Fix`?
   - **Phase 3 cross-examination cap `K`**: max rounds of `M1 ↔ M2` convergence before handing residuals to `M3`?
   - **Early convergence rule**: if round `k < N` reaches zero fatal/substantive gaps, report to the user to decide early exit vs. completing all `N` rounds.
3. **Per-Phase Model & Effort Selection Table (User Chooses Every Time)**:

| Phase | Role Slot | Core Responsibility & Isolation | Model / Effort (Ask User) |
|---|---|---|---|
| **Phase 1** | `M1` Lead Reviewer | Read-only zero-spoiler review; exclude author & pre-draft sessions | `[Ask user: Agent / model / effort]` |
| **Phase 2** | `M2` Arbitrator | Read-only; **blind-read & seal initial verdict first**, then reveal `M1` report for peer arbitration (heterogeneous model recommended) | `[Ask user: Agent / model / effort]` |
| **Phase 3** | `M1 ↔ M2` Debate | Converge disputes (up to `K` rounds); reuse Phase 1–2 windows or fresh clean windows | `[Ask user: reuse or model]` |
| **Phase 4** | `M3` Third Arbitrator | Fresh read-only window; **blind-read & seal initial verdict first**, then reveal Phase 3 report (third heterogeneous model recommended) | `[Ask user: Agent / model / effort]` |
| **Phase 5** | `M4` Revision Writer | Sole writer in sibling revision dir; executes approved items only; zero-warning compile | `[Ask user: Agent / model / effort]` |
| **Phase 6A** | `M5` Blind Verifier | **Fresh clean read-only window**; zero-spoiler blind review on revised PDF | `[Ask user: Agent / model / effort]` |
| **Phase 6B** | `M6` Rebuttal Analyst | Read-only; checks `M5` against `.tex`, PDF & local primary references (raw experiment files require per-item authorization) | `[Ask user: Agent / model / effort]` |
| **Phase 6C** | `M4` Seal Minor Fix | Applies user-approved minimal fixes, zero-warning compile & SHA-256 check | `[Ask user: Agent / model / effort]` |
| **Phase 7A** | `M7` Terminology Auditor | Read-only; verifies literature citations for math terms, flags coined jargon & defensive filler | `[Ask user: Agent / model / effort]` |
| **Phase 7C** | `M4` Final Cleaner | Applies approved terminology/filler cleanup, mechanical zero-residual scan & final seal | `[Ask user: Agent / model / effort]` |

This skill grants no tool or file permissions. Follow stricter local policy, including any mandatory prover route for substantial new proofs. Confirm the prover configuration where used; stop and report if required access is unavailable.

---

## Global Invariants (Non-Negotiable Across All Phases)

1. **Immutable Originals**: Never overwrite original `.tex`/`.bib`/PDF/plan files. Edit only in a sibling revision directory and verify every frozen original with `shasum -a 256` after every edit.
2. **Zero-Spoiler Isolation & Anti-Contamination**:
   - Exclude all author/drafting/pre-draft dual-loop (`A`/`B`) sessions and memory-inheriting sessions from `M1`, `M2`, `M3`, and `M5`.
   - Ordinary independent whole-draft review may use the original problem, frozen draft, necessary evidence and sources, never an author handoff. **Do not send that package to blind readers.** Their project inputs are only the initial goal/requirements and current frozen PDF (`M5` may also receive approved, spoiler-free public errata). Do not follow embedded pointers.
   - Check effective inputs, session history, memory (including automatic injections) and actual tool visibility before each blind pass. A fresh window or empty folder alone is insufficient. Verify file tools against the allowlist without searching excluded material. With no tools, supply complete authorized content directly; no directory is required. If isolation is uncertain, never claim zero spoilers; stop and report for a required blind pass.
   - Keep the PDF unchanged. For extraction ambiguity, supply only the approved minimal verbatim source excerpt. Isolate and log any spoiler-bearing material outside the blind context, never silently rewrite it. If necessary content cannot be supplied cleanly or a leak occurred, stop and report.
   - **Strictly forbidden for blind windows**: prior drafts, prior reviews/rebuttals, change logs, pre-draft `Spec`/`Receipt`, `runs/`, `handoff`, `proof_obligations`, `archive/`, author self-evaluations, proposed answers, risk hints or filled checklists.
   - `M2` and `M3` **must seal their blind first-pass judgment before seeing peer reports**; once revealed, label that stage "peer-arbitration", no longer "zero-spoiler".
   - When authorized, write `pdftotext` extracts and verification scripts only to isolated temporary storage; never read binary PDFs directly with raw text file readers.
3. **Eight Core Mathematical Review Criteria**:
   1. Check scope fidelity against initial goals (no overclaiming, silent shrinking, or theorem bait-and-switch).
   2. Never presume the author's claims are true.
   3. Verify sufficiency of hypotheses for every theorem, proposition, and lemma.
   4. Check function spaces, regularity, a priori estimates, compactness, limit passages, and quantifier order step by step.
   5. Verify hypotheses of every cited external theorem.
   6. Actively attempt counterexamples and extreme/degenerate parameter regimes. For small-parameter problems, use only the authorized [blank singular perturbation checklist](../singular-perturbation-checklist/SKILL.md), not project-specific prompts.
   7. Mark unverifiable external theorem numbers/constants/hypotheses explicitly as **UNVERIFIED**—never reconstruct them silently to endorse a proof.
   8. Reject self-coined jargon, over-compressed noun stacks, and process-trace prose.
4. **Terminology, Style & Objectivity**:
   - Prefer established domain terminology; every retained math term must have a verifiable primary-literature source (local original or live search: author, year, venue, DOI/arXiv or page; never fabricate citations).
   - When no fixed term is necessary, describe the mathematical object, condition, or operation directly; never coin jargon or replace one coined term with another.
   - For translated terms with non-unique conventions, attach the original English term in parentheses on first occurrence.
   - Delete sentences that only defend against imagined criticism without advancing the argument, while **strictly preserving** genuine mathematical boundaries, scope limits, and counterexample hypotheses.
   - Keep proofs formula-rich and concise; avoid gratuitous new letters/subscripts; never flatter the user; never fabricate or tamper with calculations, citations, or checks.
5. **Substantial New Proofs Gate**:
   - Freeze any new theorem, key lemma or substantial repair. Use the approved proof and verification route; preserve original outputs and gaps read-only. Before insertion, `M4` independently rechecks every step without altering proof substance. This is writer-side verification, not blind review.
   - For external proofs, check the existing ledger first: initial submission plus at most one targeted mathematical repair per theorem across phases. Neither a fresh window nor a new ID, run or version restores attempts. Stop and refer exhausted items to the user.

---

## Workflow Summary (Phases 1–7)

```mermaid
flowchart TD
    P0["Phase 0: Freeze originals & ask user for N, K, and per-phase models"] --> P1["Phase 1 (M1): Zero-spoiler lead review"]
    P1 --> P2["Phase 2 (M2): Blind first-pass seal -> Peer arbitration vs M1"]
    P2 --> P3["Phase 3 (M1 <-> M2): Cross-examination (<= K rounds)"]
    P3 --> P4["Phase 4 (M3 -> M1): Blind first-pass seal -> Third arbitration & Revision Order"]
    P4 --> P5["Phase 5 (M4): Sibling-dir revision (Tier 1 & 2A only) + 0-warning build"]
    P5 --> P6A["Phase 6A (M5): Round k/N zero-spoiler blind verification"]
    P6A --> P6B["Phase 6B (M6): Source-grounded rebuttal debate"]
    P6B --> Gate6{"User reviews round k/N: minor fix?"}
    Gate6 -- "Approved minor fix" --> P6C["Phase 6C (M4): Minimal fix, rebuild & SHA-256 check"]
    Gate6 -- "No fix needed" --> Exit6{"Check Phase 6 exit rule"}
    P6C --> Exit6
    Exit6 -- "k < N (or user adds round)" --> P6A
    Exit6 -- "0 fatal/substantive gaps & (k = N or user approves early exit)" --> P7A["Phase 7A (M7): Literature terminology & anti-filler audit"]
    Exit6 -- "k = N with fatal/substantive gaps" --> Stop6["Halt & escalate to user (do not enter Phase 7)"]
    P7A --> Gate7["User approves terminology & deletion scope"]
    Gate7 --> P7C["Phase 7C (M4): Full cleanup, mechanical zero-scan & Final Seal"]
```

Read [references/review-phases.md](./references/review-phases.md) for detailed phase-by-phase procedures, the 4-tier Revision Order structure, mechanical Phase 7C checks, and the Final Seal Checklist.
