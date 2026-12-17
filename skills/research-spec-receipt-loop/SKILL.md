---
name: research-spec-receipt-loop
description: >-
  On-demand research planning, risk decomposition, and execution workflow.
  Skip open-ended exploration by default. Consider this loop only for a concrete, testable decision about costly work after the goal and scope are frozen and before the full draft and evidence are frozen. Require all three trigger conditions and current user authorization.
  Always asks the user to choose the model, reasoning effort, and loop limit for each role before starting.
---

# Research Spec–Receipt Dual-Loop Workflow

Use this skill for **high-cost, falsifiable decisions** between freezing the research goal and freezing the full manuscript draft. Its goal is to surface missing premises, counterexamples, numerical pitfalls, and scope conflicts **before** committing to heavy proofs, batch runs, or long manuscript sections.

> **Interactive Model Selection (Mandatory Before Starting)**
> Never hardcode default models, reasoning levels, or iteration caps. Before dispatching any role, present the intake table below and ask the user to confirm the exact Agent/model/effort, role assignment, write boundaries, and round limit `L`.

---

## 0. Trigger Gate & Pre-Start Confirmation

At theorem-contract freeze, use the [blank singular perturbation checklist](../singular-perturbation-checklist/SKILL.md) as relevant, even when bypassing this loop. This skill grants no access or execution rights. Stricter local rules prevail, including mandatory prover use; stop and report if a required tool is unavailable.

Open-ended exploration does not require a Spec to try a new method. If a concrete decision arises about whether to commit to costly work, check all three conditions below and obtain the user's confirmation for this run before starting the loop.

### When to Activate (All 3 Required)
1. You can write a concrete stop rule: **"If X fails, we will not do Y."**
2. At least one applies: (a) two substantially distinct technical routes exist; (b) a load-bearing interface's assumptions, scaling, function space, or external dependency is uncertain; (c) a large derivation, codebase, or numerical campaign depends on an unverified premise.
3. Minimum complete inputs, falsifiable Pass/Fail criteria, and explicit role/tool permissions are available.

**Bypass directly** (do not use this loop) for: undefined goals (never let roles choose the research topic for the user), typos, short hand-checkable algebra, replotting with verified scripts, or pure prose polishing. If a sign or constant affects a main theorem, escalate only that obligation.

### Mandatory Opening Confirmation (Ask the User Every Time)
Fill in known project values and ask the user to choose/confirm before starting (never accept empty slots or "same as last time"; never silently swap models):

| Item to Confirm | Current Session Value (Ask User to Fill/Confirm) |
|---|---|
| **Scope & Decision** | Project path, stage, track (`Pure Theory` / `Theory + Computation`), frozen goal & baseline SHA-256, working directory, unique state ledger (`proof_obligations.md` or equivalent), stop rule ("If X fails, do not do Y"), deliverables & Pass/Fail criteria |
| **Roles, Models & Write Lock** | Primary controller entry; **Role A (Planner / Spec)** exact Agent, model & effort; **Role B (Decomposer / Receipt)** exact Agent, model & effort; visible/shared inputs, sandbox/tools, single active writer, writable paths & handback condition; external theorem prover configuration where used or required |
| **Loop Limit & Exit** | Max dual-loop rounds `L`, early exit on Pass, escalation triggers; confirm whether post-draft independent review is deferred to a separate session |

---

## 1. Core Guardrails (Non-Negotiable)

1. **Single Controller, Single State Ledger, Single Active Writer**:
   - The current user-facing session remains the sole controller, sole updater of the unique obligation ledger, and sole writer of `acceptance.md` in each run.
   - **Role A** writes falsifiable plans and `spec_vK` (or diffs); never edits authoritative manuscript/code, the ledger, or B's raw receipts; never weakens criteria after seeing failures.
   - **Role B** seals pre-flight risks first, executes authorized checks/scripts, and writes `receipt_vK`; has veto/record rights on anomalies, conflicts, and unrun items; never modifies the goal, fabricates load-bearing proofs, or claims independent review status.
   - Each authoritative artifact has **one active writer across all windows**, tracked in the obligation ledger (frozen input SHA-256, writer, writable paths, handback condition). Before transfer the controller confirms the outgoing writer and related processes have stopped writing and verifies the returned version and hashes of affected paths. Stop on stale inputs, unclear ownership or concurrent edits.
2. **Logical Two-Gate, Single-Run, Four-Part Receipt**:
   - **Gate 1 (Pre-Flight Seal)**: Before heavy computation or long derivations, Role B seals Section ① (timestamp, receipt header with dispatch binding, step-by-step decomposition, Red/Yellow risks with triggers & minimum tests).
   - **Red light** → halt affected obligations, record `NOT RUN: <reason>` below ①, return to controller & Role A. **Yellow light** → run only pre-authorized minimal probes. **Green light** → continue in the same run to fill Sections ②–④. Never overwrite prior evidence; append versioned updates.
3. **Track Separation (`Pure Theory` vs. `Theory + Computation`)**:
   - **Pure Theory**: Never fabricate unnecessary numerical experiments. Role B checks exact quantifiers, domain/BCs, function spaces, regularity, parameter uniformity, constant dependencies, exact page numbers/hypotheses of cited external theorems, and actively searches for counterexamples. Finding no counterexample proves nothing; a counterexample to one step refutes that step without silently adding unapproved hypotheses.
   - **Theory + Computation**: Split continuous mathematical statements and discrete numerical implementations into separate obligations. Run small benchmarks (closed-form / MMS / residual / Jacobian / refinement / extreme & failure cases) before batch runs. Fixed-parameter grid observations (e.g. `C(ε) h^2`) never upgrade to uniform continuous theorems.
4. **Load-Bearing Theorem Prover Gate (If Used)**:
   - Keep external theorem-prover raw outputs and self-checks read-only; never alter mathematical substance, quantifiers, or reported gaps.
   - Enforce a strict cross-phase retry cap (initial submission + at most 1 targeted mathematical fix for the same theorem; pre-flight rejections and non-mathematical I/O errors do not consume attempts; changing windows, IDs, runs or versions never resets the count). Escalate to the user if exhausted.
5. **Convergence, Stop Rules & Anti-Contamination**:
   - Stop affected obligations and escalate to the user if: `L` is reached without meeting all criteria; the same risk fails to converge across 2 consecutive rounds without new evidence; a core hypothesis is refuted; scope/goal/new dependencies must change; or theorem-prover retries are exhausted.
   - **Never allow Role A, Role B, or any drafting session to serve as a zero-spoiler blind reviewer later.** Keep author handoffs out of both independent whole-draft and blind review. Never pass `Spec`, `Receipt`, `runs/`, author answers or risk cues to blind reviewers. Check actual inputs, memory and tool visibility as described in the [handoff rules](./references/workflow-rules.md).
6. **Writing, Terminology & Objectivity Rules**:
   - Use standard domain terminology with verifiable literature citations; when no fixed term is needed, state the mathematical object, condition, or operation directly—never coin jargon or replace one coined term with another.
   - Delete sentences whose sole purpose is defensive hedging against criticism rather than advancing the argument, while preserving genuine mathematical boundaries and scope assumptions.
   - Keep proofs formula-rich and concise; never flatter the user; never fabricate or tamper with derivations, citations, or numerical results.

---

## 2. Minimal Templates

Keep the obligation ID, Spec version and run ID distinct from each invocation’s `dispatch_id` (or equivalent). Record actual dispatches and resource contention in the original run manifest/configuration, not as logical dependencies. Stale receipts never authorize writes or advancement. Apply the [per-criterion reuse rules](./references/workflow-rules.md) before acceptance.

### Template A — Plan Specification (`spec_vK`)
For small-parameter claims, select relevant questions from the same blank checklist above and state the actual acceptance tests in the Spec.
```text
Binding: obligation ID, Spec version / parent / diff, run ID, planning dispatch_id; frozen Goal version, scope & explicit non-goals, authorized read-only inputs (paths + SHA-256), sharing boundary, output path / active writer / handback condition. (Inline necessary text if recipient lacks file read access.)
Decision: "If X fails, we will not do Y"; candidate proposition/method, exact quantifiers & hypotheses, verified vs. pending dependencies, alternative route (or why none); load-bearing theorem IDs & external prover boundary (if any).
Criteria: positive reference/benchmark, most dangerous degenerate case/counterexample; per-obligation check action, observable output, Pass / Fail / Inconclusive rules, and cancelled work on Fail.
[Pure Theory]: domain/BCs, function spaces, regularity, parameter uniformity, allowed constant dependencies, exact source page & hypotheses of external theorems.
[Hybrid Computation]: separate continuous vs. discrete obligations; code/data/script versions, units/seeds/parameter blocks & adversarial inputs, closed-form/MMS reference, tolerances, small-benchmark-to-batch gate.
```

### Template B — Risk Decomposition & Execution Receipt (`receipt_vK`)
```text
Header: obligation ID, bound Spec version, run ID, execution dispatch_id & input SHA-256; Role B identity, actual tools/permissions, receipt version & prior evidence pointers.
1. [Pre-Flight Sealed] Seal timestamp, step-by-step decomposition & prerequisites; each Red/Yellow risk = trigger + impact + lowest-cost test/clearance condition. Gate verdict (Red halt / Yellow bounded probe / Green go), authority & timestamp. (Mark halted items "NOT RUN: <reason>".)
2. [Actual Observations] Executed actions; per-obligation parameters or derivation location, criterion ID, dispatch_id, sub-object input/dependency/environment fingerprints, observed output, raw evidence path & SHA-256, coverage. Keep all failures/anomalies; mark unexecuted checks "NOT RUN/NOT VERIFIED: <reason>" (never fill 0). Include reproducible commands/env for code, or premise checks/counterexamples for theory.
3. [Gap Analysis] Per-obligation verdict vs. frozen Spec (Pass / Fail / Inconclusive); all deviations, open obligations, affected dependencies, and unsupported conclusions. Reference unique ledger IDs only—do not maintain a second state table.
4. [Handback] Strongest defensible manuscript claim per item & its evidence category; minimal targeted revision + re-check condition for Role A (or "No revision needed; ready for controller acceptance"); returned paths, versions & hashes; proposed next owner and any required user/prover decision. (No write transfer or independent review by sign-off.)
```

For full evidence categories, incremental lock rules, and Phase 5 / post-draft handoff details, read [references/workflow-rules.md](./references/workflow-rules.md).
