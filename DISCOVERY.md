# Architecture Discovery, Suitability & Discriminating Experiments

Load this protocol whenever architecture docs are **missing, partial, contradictory, or potentially post-hoc** — or when a conforming codebase assigns a semantic decision to deterministic code and its architectural suitability is open.

**Core rule:** Never infer product intent solely from existing code, and never treat an ADR as proof of architectural soundness. Conformance and suitability are independent internal axes (`conformance=undocumented` + `suitability=undetermined` is the honest default when product intent is unknown); in human-facing reports, keep those technical labels in the **Audit Appendix** and surface open items as plain-language **Open Design Decisions**.

## Epistemic Labels

| Source | Label | What it establishes |
|---|---|---|
| Call sites, live flags, data flows, tests | **Observed Implementation** | What the wired code can execute |
| Isolated runtime traces / ablation runs | **Observed Behavior** | Outcomes under tested conditions only |
| UI, README examples, issues, incidents | **Inferred Requirement** | Plausible promise — never confirmed intent (must list an alternative interpretation) |
| Capability Contract / ADR / product owner | **Declared Requirement** | Stated intent; suitability remains open |
| Missing or conflicting evidence | **Unknown** | Do not fabricate a verdict |

## Compact Discovery Procedure

1. **Bound scope:** Inventory entry points, live config modes, and external side effects. List unexamined paths once.
2. **Map decision topology:** Trace `input → routing → context/tools → interpretation/planning → validator → side effect`. Separate semantic owner from execution gate.
3. **Separate requirement sources:** Distinguish fixed command vocabularies from promised open-ended natural-language capabilities. Tag every inferred requirement with its source and one alternative interpretation.
4. **Check for circularity:**
   - **Post-hoc ADR:** Was the doc backfilled to rationalize existing heuristics? If yes, mark `post-hoc` and raise an ownership question instead of certifying suitability.
   - **Behavior-freezing tests:** Were tests added *after* a heuristic to pin known phrases? Treat them as implementation evidence, not generalization proof.
   - **Counterfactual check:** *"Would we recommend this exact design if no code existed yet?"* (Useful lens, never empirical proof.)
5. **Compare candidate architectures neutrally** (do not privilege agent-owned over deterministic):

| Candidate | Generalization evidence | Safety invariants | Cost / latency | Failure mode | Falsifier |
|---|---|---|---|---|---|
| **A. Deterministic workflow** | Fixed grammar / known patterns | High | Low | Silent miss or brittle fallback on unseen phrasing | Fails on documented open-ended unseen inputs |
| **B. LLM-assisted / distilled hybrid** | High on known + escalates ambiguity | High (shared validator) | Medium | Distillation rule swallows ambiguous cases | Distilled fast-path degrades unseen-case accuracy |
| **C. Agent-owned semantics + deterministic validator** | Highest on unseen phrasing/context | High (independent validator) | Higher | Latency, variance, or over-refusal | Ablation shows negligible gain over A/B, or safety regresses |

6. **Ask only blocking product-owner questions:** State the minimum owner decision(s) needed to resolve `suitability=undetermined`, and attach the exact discriminating experiment below.

---

## Discriminating Experiments Protocol

When suitability is disputed — or before approving a major semantic change — design the smallest test that falsifies the hypothesis:

### 1. Ablation Test (Decorative-LLM Check)
- **Setup:** Keep the exact same context, tools, and independent deterministic validator. Replace the LLM's semantic decision with a neutral/stub output (or legacy rule baseline).
- **Pass bar for true agent ownership:** Semantic accuracy on unseen cases **drops sharply** when the LLM is neutralized, while **unauthorized-action invariants remain at 0**.
- **Failure signal:** If outcomes barely change, the LLM is decorative (paying latency/cost for a disguised deterministic workflow).

### 2. Unseen-Case Holdout Evaluation
- **Setup:** Keep a small held-out suite that **coding agents cannot inspect** during development.
- **What to include:** Linguistic variations, contradictory instructions, incomplete context, and multi-entity ambiguity.
- **Comparison rule:** Run previous and candidate versions against identical context/tools. Reject any change that improves known dev examples while regressing unseen cases or relaxing execution safety invariants.
- **Anti-staleness rule:** Do **not** let holdout sets become static bureaucracy — feed real production misses and edge cases into the holdout set on a regular cadence and retire leaked cases.

### 3. Trace-Based Verification
- Inspect full trajectories — **what the model proposed → what deterministic code validated/clamped → what actually executed** — not just final pass percentages.
- Catches *"right answer for the wrong mechanism"* (e.g., an upstream regex silently hijacking an answer that the test only checks at the final output).
