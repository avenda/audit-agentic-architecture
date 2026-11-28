# Architecture Discovery & Suitability Protocol

Use this protocol whenever architecture documentation is missing, partial, contradictory, or potentially self-justifying. The three audit questions are **independent**:

1. **Discovery:** What architecture is demonstrably implemented?
2. **Suitability:** Is that architecture appropriate for the product capabilities and constraints?
3. **Conformance:** Does implementation match any independently identified architectural commitments?

**Never infer product intent solely from code.** Existing code can reveal behavior, not whether the behavior is what the product owner wants. Existing ADRs are evidence of a decision, not evidence that the decision was sound.

## Evidence and epistemic labels

Maintain a separate ledger for:

| Source | Label | What it may establish |
|---|---|---|
| Call sites, live flags, data flows, tests | **OBSERVED IMPLEMENTATION** | What code is capable of doing along traced paths |
| Runtime traces or isolated tests | **OBSERVED BEHAVIOR** | Outcomes under the observed conditions only |
| User-facing interface, README examples, issues, incidents | **INFERRED REQUIREMENT** | A plausible product promise, not confirmed intent |
| ADR/spec/product owner statement | **DECLARED REQUIREMENT** | Stated intention; its suitability remains open |
| Auditor proposal | **HYPOTHESIS** | Candidate architecture requiring evaluation |
| Missing/conflicting evidence | **UNKNOWN** | Cannot draw a responsible conclusion |

Each inferred requirement must link to its source and give at least one plausible alternative interpretation. Never upgrade inference to declaration without explicit product-owner evidence.

## Architecture discovery procedure

1. **Bound the scope:** inventory entry points, externally visible effects, configuration modes, and high-risk pathways. State what was not examined.
2. **Reconstruct decision topology:** trace input → routing → context acquisition → interpretation/planning/tool selection → checks → side effect. Mark every owner and authority mode; separate execution permission from semantic authority.
3. **Extract capability candidates:** inspect user-facing interfaces, tests, README examples, issue history, and incidents. Record who promised what, if anybody. Distinguish fixed command languages from open-ended natural-language tasks.
4. **Collect constraints:** latency, cost, privacy, determinism, auditability, safety, failure modes, regulatory/operational restrictions, available context, and testability. Unknown constraints remain unknown.
5. **Form competing architectural hypotheses:** consider (A) deterministic workflow, (B) LLM-assisted workflow, (C) agent-owned reasoning with deterministic safeguards, and other viable alternatives. Do not privilege C.
6. **Design discriminating experiments:** unseen-case behavior, trace inspection, agent-output ablation, context/tool ablation, cost/latency, failure recovery, and authorization invariants. Define what evidence would falsify each recommendation.
7. **Ask only blocking ownership questions:** identify the minimum product-owner decisions required to choose among architectures; deliver a useful provisional report without fabricating answers.

## Report classifications: two independent axes

**Conformance axis:** `violation` | `conforms` | `undocumented` | `not_assessed`.

**Suitability axis:** `supported` | `questionable` | `undetermined` | `not_assessed`.

Use `supported` only when capability requirements and empirical outcomes justify it; documentation alignment alone is never sufficient. Never use `legitimate deterministic workflow` as the default for `undocumented` cases.

Retain diagnostic capability labels (ownership violation, missing capability, starvation, intentional restriction, deterministic workflow) as **secondary descriptors**, not as an exhaustive forced choice. Where product intent is unknown, classify `undetermined`, not `legitimate` and not `violation`.

## Suitability comparison worksheet

| Candidate | Capability/generalization evidence | Safety/invariants | Cost/latency | Failure behavior | What would falsify it |
|---|---|---|---|---|---|
| Deterministic workflow | ... | ... | ... | ... | ... |
| LLM-assisted workflow | ... | ... | ... | ... | ... |
| Agent-owned semantics + deterministic validator | ... | ... | ... | ... | ... |

No recommendation should depend on architecture fashion or model call counts. For high-stakes systems do not activate new execution authority as part of the audit.

## Anti-circularity checks

- If documentation was produced by reverse-engineering existing code, label it **post-hoc**. It is not independent justification of ownership.
- If a behavior test was written after the implementation, investigate whether it merely freezes the current behavior.
- Explicitly consider whether a deterministic owner was chosen because a simpler local fix passed tests, rather than because it matched product requirements.
- An apparent agent might be configured `off`, `shadow`, `advisory`, or its output might never be consumed.
- Lack of evidence means uncertainty, not a clean bill of health or proof of failure.

## Falsification and repeatability

Use independent reviewers to attack **both** (a) findings of drift and (b) architectural recommendations. Run controlled behavior experiments only in environments verified isolated from production. Report the exact scope, setup, inputs, outputs, and evidence gaps. Disclose model judgement variance.

For missing documentation, explicitly include the question: **"Would this exact design still be recommended if no code existed yet?"** Do not confuse that counterfactual with empirical proof.
