# Smell Catalog — with legitimate variants

Each entry: definition, evidence to gather, and the **legitimate variant** that must NOT be reported. A smell is only a lead; the finding is the causal chain (input → reachable path → semantic decision owner → boundary → consequence) plus demonstrated violation of the intended decision contract.

## 1. Agent bypass
Code paths that skip the agent's decision entirely on inputs the agent was intended to own.
**Evidence**: reachable call path where the agent is never invoked; intended owner declared as agent in docs/spec.
**Legitimate**: routing/dispatch before interpretation (e.g., a fixed-format protocol router excludes out-of-scope messages when its contract permits that); fail-open/fail-closed guards documented as safety invariants.

## 2. Semantic ownership leakage
Deterministic code re-interprets meaning — inventing references, defaults, or intents — rather than enforcing a constraint.
**Evidence**: downstream code overwrites or substitutes fields the agent produced, with a value derived from hardcoded heuristics rather than the input's meaning.
**Legitimate**: overwriting a *malformed* agent field with a *refusal* (refuse, don't invent); clamping numeric outputs to safe ranges.

## 3. Heuristic accumulation
Layers of phrase lists / keyword rules that collectively re-make a semantic decision the agent already made.
**Evidence**: multiple stacked string-matching helpers, each able to flip the final decision; the agent's decision survives only when the heuristics abstain.
**Legitimate**: heuristics that only *narrow toward refusal* (a refusal reads loosely, a widening reads strictly); documented defense-in-depth where each layer is an execution-safety invariant.

## 4. Hardcoded conversational decision trees
if/elif ladders over message content standing in for interpretation.
**Evidence**: branching on raw input text that decides meaning (which position to close, what the user wants) when an agent is declared owner.
**Legitimate**: grammar/command dispatch on a *fixed command vocabulary* the product defines (e.g., `!pause`), where no semantic interpretation was ever promised.

## 5. Shadow-only intelligence mistaken for active authority
An agent whose output never gates production behavior while docs imply it does.
**Evidence**: agent output consumed only by logging/metrics paths; production decision made elsewhere; docs/spec claim the agent decides.
**Legitimate**: deliberate shadow mode, documented (ADR/spec says "shadow-only by design, promotion is a separate decision") — report as *intentional autonomy restriction*, not drift.

## 6. Context starvation
The agent owns the decision but the caller strips or never supplies the evidence it needs.
**Evidence**: prompt lacks live state/history/tools the decision semantically requires; the model's failures trace to missing context, not missing authority.
**Legitimate**: deliberately minimal context documented as cost/scope tradeoff with an accepted error budget.

## 7. Duplicated semantic interpreters
The same meaning decided twice — agent + rules — with the deterministic one silently winning conflicts.
**Evidence**: two implementations of the same semantic question on one path, precedence resolved in favor of the deterministic one without documentation.
**Legitimate**: deterministic *veto* on safety grounds (documented), where the agent's interpretation is preserved and the veto is visible (alert/ledger row).

## 8. Validator overreach
A validator that substitutes its own semantic answer instead of rejecting or flagging.
**Evidence**: validator returns a rewritten decision (different reference/target/intent), not a pass/fail.
**Legitimate**: validators that reject, clamp, or annotate — anything that leaves the semantic choice to the owner or refuses loudly.

## 9. LLM output overridden downstream
Post-processing that rewrites the decision rather than constraining it for safety.
**Evidence**: field rewritten to a semantically different value after the agent returns, without refusal.
**Legitimate**: normalization (case, units, enum mapping), clamps, and refusal-on-invalid — transformations that preserve meaning.

## 10. Graphs that predetermine decisions advertised as autonomous
A workflow/agent graph whose fixed edges make every "choice" in advance.
**Evidence**: advertised autonomy in docs vs a graph with no branch that depends on agent output.
**Legitimate**: deterministic pipelines honestly described as deterministic.

## 11. Behavioral tests that mask drift
Tests asserting the current hardcoded behavior, so drift passes CI.
**Evidence**: tests that pin the heuristic's output rather than the intended contract; regression tests added *after* a heuristic was introduced, encoding it as spec.
**Legitimate**: tests that pin a *safety invariant's* output (refusals, clamps) — those SHOULD be pinned.

## False-positive discipline

- Phrase-matching on code (seeing `re.match`, a keyword list, a state machine) is a lead, never a finding.
- Name similarity (a class called `AgentInterpreter`) proves nothing; inspect call sites and reachable paths.
- A finding requires: (a) intended owner is the agent (declared), (b) actual owner is deterministic code on a reachable, config-enabled path (implemented), (c) the deterministic code makes a *semantic* choice, not a safety constraint, (d) an observable consequence. Missing (a) → category 5 (legitimate deterministic workflow). Missing (b) → unreachable/missing capability. Missing (c) → not a finding.
- Ask the falsification questions (SKILL.md Phase 3) before believing your own draft.

## Documentation-absence and post-hoc specification traps

- No ADR or capability contract is **not** evidence that deterministic interpretation is the correct design. It is also **not** evidence that an agent was intended. Report `conformance=undocumented`, assess suitability separately, and state the unknowns.
- An ADR backfilled from current code may show conformance without justifying architectural choice. Assess whether the behavior serves user-facing capabilities and compare alternatives.
- An existing suite that passes for hardcoded phrases may reflect implementation rather than independently specified requirements. Treat it as behavior evidence, not sufficient generalization proof.
- Fixed command vocabularies can be excellent deterministic architecture. Do not escalate them into autonomy problems without evidence of open-ended semantics as a requirement.
