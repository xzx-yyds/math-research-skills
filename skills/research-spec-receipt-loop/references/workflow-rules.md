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
- For dependencies in the existing ledger, record only direct prerequisites and exceptional blockers. Derive affected dependents by following those links in reverse; do not maintain a second invalidation list, prescribe a fixed column layout or repeat common gates per row.
- In the original run manifest and `acceptance.md`, link each criterion to its obligation, Spec version, run and actual `dispatch_id`, the relevant sub-object’s input, dependency and environment fingerprints, evidence hash/location and coverage. Preserve prior records. A late or superseded receipt is evidence only, not permission to write or advance.
- The controller may reuse accepted evidence only after checking and recording that it is intact and the relevant inputs, dependencies, environment and criterion are unchanged. Unrelated edits do not force a rerun. Assess never-accepted artifacts against current criteria; never splice incompatible versions into a pass. Changing criteria requires user approval.
- Reopen only affected obligations and their dependent closure for material changes, missing or corrupt evidence, or a confirmed refutation; record cause and scope. Check even a late counterexample against the exact step or proposition, current hypotheses and conclusion. Archive inapplicable cases; leave uncertain cases pending. A broken step need not falsify the theorem. If the target or a core assumption falls, stop that item and refer it to the user.

## 3. Role B Veto & Non-Erasure
- Role B's raw rejections, failures, and unrun records are archived verbatim in `runs/<run_id>/` and linked in the unique ledger where the controller confirms they block current work.
- Role A cannot delete Role B's blockers by disagreement; even if the user authorizes continued exploration, a failed or unrun check remains recorded as `FAIL` / `NOT RUN` until actually re-verified.

## 4. Handoff to Post-Draft Independent Review
- A working handoff is a non-authoritative snapshot: stop point, next action, optionally unrecorded local dead ends. For status, write ownership, attempts spent and formal failures, point only to the ledger/original run. Supply necessary authorized text separately to recipients without read access. Never forward the author handoff to independent reviewers.
- Freeze the full draft and evidence. Ordinary independent whole-draft review receives the original problem, frozen draft, necessary evidence and sources, not author commentary. For [`math-paper-independent-review`](../../math-paper-independent-review/SKILL.md), use its narrower blind allowlist instead; do not forward the ordinary evidence package.
- Verify effective inputs, session history, automatically injected memory and actual tool visibility. A fresh window or empty folder alone is insufficient. Verify file access against the allowlist without scanning excluded materials; for tool-free work supply the complete allowed content inline. If isolation is unverifiable, do not claim zero spoilers; stop and report when required.
- When starting post-draft blind review, re-confirm scope and standard run bundle, Stage 1 single vs. dual heterogeneous blind review, Stage 3 post-revision blind rounds `N`, early-exit policy, and all three role slots (`R1`/`R2`/3A blind reviewers, `Arb` source arbiter, `W` sole revision writer; confirm `R3` only if triggered) with the user from scratch.
- Exclude Role A, Role B, and any session inheriting their context/memory from all blind-review roles (`R1`, `R2`, Stage 3A reviewers, and `R3`).
- Exclude `Spec`, `Receipt`, pre-flight logs, `runs/`, `proof_obligations`, and author self-evaluations from all blind-review inputs. Pre-draft dual-loop passes never reduce post-draft review rounds `N`.

## 5. Limited Use During Post-Review Revision (Stage 2)
- Do **not** restart research-route dual-loop rounds during post-review manuscript revision.
- The sole revision writer (`W`) may borrow the pre-flight/receipt format strictly for approved blocking/high-priority items (`Tier 1` / `Tier 2A`) from the final revision order (treating the order itself as the `Spec`), without expanding into optional enhancements (`Tier 2B`) or altering preserved sections (`Tier 3`). If an order item itself is flawed or requires scope expansion, halt that item and escalate to the controller/user.
