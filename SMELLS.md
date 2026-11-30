# Smells & Deterministic Change Classification

Use this file for both **PR/diff reviews** and **full codebase audits**. A smell is a lead, never a verdict on its own. A finding requires a falsifiable causal chain (`input → reachable path → semantic decision owner → boundary → observable consequence`).

## 3-Way Classification for Deterministic Changes

Moving logic from an LLM to deterministic code is not automatically drift. Classify every deterministic rule, pre-processor, router, or post-processor on an agentic path into one of three buckets:

| Classification | Criteria | Verdict |
|---|---|---|
| **Legitimate Safeguard** | Constrains execution, permissions, bounds, or malformed outputs without inventing alternative semantic meaning (refuse/clamp, never rewrite intent). | **Keep / Approve** |
| **Healthy Explicit Distillation** | Moves a mature, frequent, predictable pattern to deterministic code for cost, latency, or predictability **and** (1) updates the Decision Ownership Map explicitly, (2) preserves agent fallback for ambiguous/open-ended inputs, and (3) verifies unseen-case generalization does not regress. | **Approve** (good engineering) |
| **Silent Architectural Drift** | Encodes semantic interpretation in code/regexes/if-else without updating ownership, silently degrades generalization on unseen inputs, or leaves the LLM decorative while still paying its cost/latency. | **Flag / Block** |

*Engineering hygiene note:* Fast-path syntax checks or protocol dispatch that reject invalid/out-of-scope payloads before invoking the LLM are **Legitimate Safeguards** (or explicit routing), not drift — provided they do not silently drop valid open-ended inputs the agent is supposed to interpret.

---

## Smell Catalog (with Legitimate Variants)

### 1. Agent bypass
Code paths that skip the agent on inputs the agent is intended to own.
- **Evidence:** Reachable path never invokes the agent; contract declares agent ownership.
- **Legitimate:** Fixed-protocol routing excluding out-of-scope payloads per contract; explicit distilled fast-path with documented ownership; fail-closed safety guards.

### 2. Semantic ownership leakage
Deterministic code invents meaning (references, defaults, or intents) instead of enforcing a constraint.
- **Evidence:** Downstream code substitutes an agent-produced field with a value guessed by hardcoded heuristics.
- **Legitimate:** Replacing a *malformed* field with a *refusal* (refuse, don't invent); clamping numeric outputs to safe bounds.

### 3. Heuristic accumulation
Stacked keyword lists or regex rules that collectively re-decide what the agent already decided.
- **Evidence:** Multiple string-matching layers able to flip the semantic outcome; the agent's choice survives only when heuristics abstain.
- **Legitimate:** Heuristics that only *narrow toward refusal* as documented defense-in-depth execution invariants.

### 4. Hardcoded conversational decision trees
`if/elif` ladders over free-form text acting as semantic interpretation.
- **Evidence:** Branching on raw natural-language text to decide user intent/target when an agent owns interpretation.
- **Legitimate:** Command dispatch on a *fixed command vocabulary* (e.g., `/pause`, `!cancel`) where open-ended semantics were never promised.

### 5. Shadow-only intelligence mistaken for active authority
Agent output is logged or metered while production behavior is decided elsewhere, contradicting docs.
- **Evidence:** Agent output consumed only by telemetry/logging paths; docs imply active authority.
- **Legitimate:** Deliberate, documented shadow mode (report as *intentional autonomy restriction*, not drift).

### 6. Context starvation
The agent owns the decision, but callers withhold the live state, history, or tools needed to make it.
- **Evidence:** Prompt/toolset omits information semantically required; agent errors trace to missing context rather than model incapacity.
- **Legitimate:** Explicitly minimal context documented as a cost/scope tradeoff with an accepted error budget.

### 7. Duplicated semantic interpreters
Both agent and deterministic rules answer the same semantic question, with rules silently winning conflicts.
- **Evidence:** Two semantic implementations on one path; deterministic branch overrides agent silently.
- **Legitimate:** Documented deterministic *safety veto* where the agent's interpretation is preserved and the veto is logged/surfaced explicitly.

### 8. Validator overreach
A validator substitutes its own semantic answer rather than rejecting, clamping, or flagging.
- **Evidence:** Validator returns a rewritten target/intent instead of pass/fail/refusal.
- **Legitimate:** Validators that reject, clamp, or annotate while leaving semantic choice to the owner or refusing loudly.

### 9. LLM output overridden downstream
Post-processing rewrites the agent's semantic decision without refusal.
- **Evidence:** Field mutated to a semantically different value after the agent returns.
- **Legitimate:** Meaning-preserving normalization (casing, units, enum canonicalization), clamps, and refusal-on-invalid.

### 10. Predetermined graphs advertised as autonomous
An agent graph or multi-agent workflow whose fixed edges predetermine every branch.
- **Evidence:** Docs advertise dynamic autonomy, but graph transitions do not depend on agent reasoning.
- **Legitimate:** Deterministic workflows honestly documented as workflows.

### 11. Behavioral tests that mask drift
Tests asserting hardcoded phrase matches so drift stays green in CI.
- **Evidence:** Tests pin heuristic outputs or known development phrases; regression tests added *after* a rule was introduced to freeze it as spec.
- **Legitimate:** Tests pinning *safety invariants* (refusals, permission blocks, clamps) — those should stay pinned.

### 12. Decorative LLM (Ablation Failure)
The LLM is invoked on the active path (paying latency and token cost), yet neutralizing its semantic decision yields virtually the same outcome.
- **Evidence:** Replacing the agent's decision with a neutral/stub output (ablation) preserves pass rates on semantic cases, or static tracing shows upstream/downstream rules control every reachable outcome.
- **Legitimate:** LLM explicitly scoped to non-blocking enrichment (e.g., summarizing or formatting a deterministic decision) when documented as such.

---

## False-Positive Discipline

- Seeing `re.match`, a keyword list, or a state machine is a **lead**, never a finding.
- Class or function names (e.g., `AgentRouter`) prove nothing — inspect live call sites, config flags, and downstream consumers of every output field.
- A **Conformance drift finding** requires: (a) agent declared as intended owner, (b) deterministic code owns the semantic decision on a reachable, enabled path, (c) the code makes a *semantic* choice (not a safety constraint or healthy explicit distillation), and (d) an observable consequence.
- **When (a) is missing** (no contract or ADR): do **not** call it a "legitimate deterministic workflow" and do **not** fabricate drift. Record `conformance=undocumented` and evaluate `suitability` separately via [DISCOVERY.md](DISCOVERY.md).
- **When (a) exists but was backfilled from existing code (post-hoc ADR):** treat conformance as satisfied only on paper, and raise an **ownership/suitability question** rather than certifying the design.
