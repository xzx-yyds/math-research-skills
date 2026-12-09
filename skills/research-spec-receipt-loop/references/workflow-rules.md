# Detailed Guardrails & Reference Rules (`research-spec-receipt-loop`)

## 1. Evidence Categories (No Automatic Score Promotion)
Label every claim in the state ledger and manuscript by evidence type and exact coverage—never collapse distinct categories into an auto-promoting ladder:
- **Conjecture**
- **Formal Derivation** (list all unproved steps explicitly)
- **Exact Counterexample / Verified Primary Literature Source** (scoped strictly to the stated assertion)
- **Finite Numerical Observation / Small-Benchmark Pass** (scoped to tested discrete parameters only)
- **External Prover Raw Output + In-App Self-Check** (status: pending full-manuscript review)
- **Writer Full Independent Re-Derivation** (author-side self-check, not blind review)
- **External Independent Review Pass** (clean context, read-only)
- **Machine-Checked Formal Proof** (scoped strictly to checked statements and axioms)

Passing a `Spec` accepts only its contracted deliverable; it never automatically certifies the full paper's claims.

## 2. Incremental One-Way Lock
- Lock verified lemmas, benchmarks, and interfaces by `(statement/implementation + hypotheses/dependencies + version/SHA-256 + verified scope)`.
- Unchanged locked items require only reference-consistency checks; do not re-run them merely for stylistic preference.
- Reopen incrementally **only** upon: (1) a genuine new counterexample, (2) a substantive change in inputs/premises/implementation, (3) corrupted/missing evidence, or (4) explicit user authorization. Record the reason, invalidated scope, and dependency closure in the unique ledger while preserving prior versions read-only. Changing success criteria requires user approval and never retroactively certifies prior runs.

## 3. Role B Veto & Non-Erasure
- Role B's raw rejections, failures, and unrun records are archived verbatim in `runs/<run_id>/` and linked as blockers in the unique state ledger.
- Role A cannot delete Role B's blockers by disagreement; even if the user authorizes continued exploration, a failed or unrun check remains recorded as `FAIL` / `NOT RUN` until actually re-verified.

## 4. Handoff to Post-Draft Independent Review
- Once the full draft and evidence are frozen (source, bibliography, compiled PDF, build logs, evidence pointers), hand off to [`math-paper-independent-review`](../../math-paper-independent-review/SKILL.md).
- Re-confirm all post-draft reviewer models, reasoning efforts, `K`, `N`, and early-exit policy with the user from scratch.
- Exclude Role A, Role B, and any session inheriting their context/memory from `M1`, `M2`, `M3`, and `M5`.
- Exclude `Spec`, `Receipt`, pre-flight logs, `runs/`, `proof_obligations`, and author self-evaluations from all blind-review inputs. Pre-draft dual-loop passes never reduce post-draft review rounds `N`.

## 5. Limited Use During Post-Review Revision (Phase 5)
- Do **not** restart research-route dual-loop rounds during post-review manuscript revision.
- The sole revision writer (`M4`) may borrow the pre-flight/receipt format strictly for approved blocking/high-priority items from the final revision order (treating the order itself as the `Spec`), without expanding into optional enhancements or altering preserved sections. If an order item itself is flawed or requires scope expansion, halt that item and escalate to the controller/user.
