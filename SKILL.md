---
name: audit-agentic-architecture
description: Read-only audit of whether the codebase actually delegates intended reasoning, planning, interpretation, and tool-selection to the LLM agent, or deterministic code has taken over. Traces decision ownership on real execution paths, falsifies every finding, and produces a visual HTML report with evidence-graded findings. Hand off a chosen finding to brainstorming afterwards.
disable-model-invocation: true
---

# Audit Agentic Architecture

Answer one question with falsifiable evidence, not opinions:

> Does this codebase actually delegate the intended reasoning, planning, interpretation, and tool-selection capabilities to the LLM agent — or has deterministic code gradually taken over those responsibilities?

This is not a regex linter. More LLM calls is not better architecture. Deterministic code is not a defect. A finding exists only when a causal chain shows a semantic decision whose intended owner is the agent but whose actual owner is hardcoded semantics — or a claimed capability that has no mechanism behind it.

## RUN CONTRACT (read the whole contract before Phase 1)

1. **The audit is read-only with respect to the audited repository**, including indirect side effects:
   - Do NOT run repository tests, imports, scripts, migrations, or application entry points unless you have first assessed their side effects (test suites can write to production storage; `.env` can point at prod).
   - If controlled runtime verification is needed, use an isolated environment with dummy credentials. NEVER access production broker mutations, production databases for writes, or external execution endpoints.
   - No file writes into the repo, no commits, no branches, no pushes, no deploys.
2. **Reports go to the OS temp directory** (`$TMPDIR`, fallback `/tmp`): `agentic-architecture-audit-<timestamp>.html`. Persisting a report or touching the repo happens only on explicit user request.
3. **If runtime evidence cannot be collected safely, grade the finding `Probable` or `Hypothesis`.** Never invent verification.
4. Static inspection never proves runtime behavior, and neither proves model generalization.

## Evidence model

For every claimed capability, record three levels independently:

| Level | Source | Proves |
|---|---|---|
| Declared | specs, ADRs, docs, prompt text | intended ownership only |
| Implemented | call sites, config, flags, **reachable** paths | ownership as wired |
| Observed | runtime traces, controlled tests, replays | what actually happens |

Track **semantic decision authority** (who decides meaning: intent, references, plan, tool choice) separately from **execution authority** (who may act on the broker/system). A hardcoded gate can be a legitimate execution invariant while leaking semantic authority — the report may say both.

Every semantic decision site on a traced path gets: intended owner, actual owner (`agent` / `deterministic code` / `agent-with-hardcoded-override` / `nobody` / `unreachable`), the agent output's authority mode at that consumption site (`authoritative` / `advisory` / `shadow` / `ignored` / `bypassed` / `not reached`), and evidence (file:line + quoted code + config values).

## Process

### Phase 1 — Scope and intent (declared layer)

- If the user named a direction, take it. Otherwise find hot spots via `git log --oneline`.
- Read domain docs, `docs/superpowers/specs/`, `adr/`, glossary equivalents. List **claimed capabilities and intended decision owners**. `unknown` where undocumented.
- Inspect configuration and runtime modes (env vars, flags, feature gates). This is where documented intent and runtime behavior diverge.

### Phase 2 — Path tracing (independent subagents)

Dispatch fresh-context subagents (they must receive the fixture-independent instructions, not this session's conclusions):

- **Path tracers** (one per representative execution path, input → external side effect): fill the decision-ownership table, record evidence at every site. They report evidence, not opinions.
- **Config/reachability tracer**: which paths are enabled, disabled, shadow, unreachable under current configuration.
- **Test tracer**: what behavior is actually asserted; which tests assert the current hardcoded behavior rather than the intended contract (drift masked by green CI).

### Phase 3 — Falsification pass (separate fresh-context subagents)

For each drafted finding, a subagent that sees ONLY the finding and its locations must actively attack it:

- Is the code unreachable in the current configuration?
- Is the feature disabled in production?
- Is the deterministic rule an authorized safety invariant (ADR/spec/deliberate design)?
- Does the LLM still own the semantic interpretation, with the rule only constraining execution?
- Is the behavior limited to tests or shadow mode?
- Does a legitimate ADR explain the design?

A finding survives only with the attack documented and answered. Killed findings go to the report's **Falsified candidates** section with the reason. LLM agreement is not independent proof; reproducible execution evidence outranks reviewer consensus.

### Phase 3.5 — Architectural-suitability assessment (documentation is not soundness)

An ADR, spec, or AGENTS.md statement is evidence of **intent**, never proof that
the ownership decision was **architecturally correct**. The drift you are hunting
may have originated when a coding agent assigned semantic responsibilities to
deterministic code and then documented that assignment.

So: when the implemented architecture *conforms* to its documentation but the
documented owner of a **semantic** decision (interpretation, reference
resolution, planning, tool choice) is deterministic code, do NOT report a
conformance finding — and do NOT certify it as fine either. Emit an
**ownership-decision question**:

- What semantic decision is documented as deterministic, and by which document?
- What incident or reasoning did the document record for that choice?
- What would the alternative owner (agent with deterministic safety clamps and
  refusal-on-uncertainty) change about the failure modes — in both directions?
- What measurement (replay corpus, unseen-case evaluation, ablation) would
  decide between them?

Ownership-decision questions are handed to the `agentic-architecture` design
skill / `brainstorming` — the audit raises the question with evidence; it does
not answer it, and it never assumes LLM ownership is automatically better.
Conformance findings and suitability questions are reported in separate report
sections and never conflated.

### Phase 4 — Capability-gap analysis

Classify each capability into exactly one of:

1. **Semantic ownership violation** (drift finding)
2. **Missing agent capability** — claimed, no mechanism/context/tools exist
3. **Context/tool starvation** — agent owns the decision but gets insufficient evidence
4. **Intentional autonomy restriction** — documented and deliberate; legitimate
5. **Legitimate deterministic workflow** — no agent was ever intended to own it

Do not assume more autonomy is desirable. If falsification kills every candidate, the report must conclude **"no changes are justified."**

### Phase 5 — HTML report

Write `agentic-architecture-audit-<timestamp>.html` to the temp dir, open it, report the absolute path. Format: [REPORT.md](REPORT.md). Every finding card carries the full causal chain:

```
Input → reachable execution path → semantic decision owner →
validation/execution boundary → observable consequence
```

Classification: **Confirmed** (chain closed with observed evidence) / **Probable** (implemented-level chain, observation missing) / **Hypothesis** (declared–implemented mismatch, chain partly unverified).

Each finding records supporting evidence, **missing evidence**, and **alternative explanations**. Regex usage, deterministic validation, state machines, and workflows are non-findings unless the causal chain shows the intended decision contract is violated (e.g., a validator inventing an alternative semantic decision rather than enforcing a constraint).

The report ends with a **coverage section**: capabilities identified, execution paths examined, paths NOT examined, runtime configurations assessed, missing evidence, known limitations. Representative paths never imply complete coverage.

### Phase 6 — Handoff (user chooses; audit never implements)

Ask which finding to explore. Only on the user's choice, invoke the `brainstorming` skill with the finding's evidence bundle: evidence, constraints, the proposed **capability contract** (who owns which decisions; which invariants are preserved), and validation criteria.

## Safe migration guidance (consequential findings: live authority, money, infra)

- Production authority is preserved until explicitly approved.
- Propose shadow evaluation → replay of historical inputs → paper execution → controlled cutover.
- Independent deterministic validation stays. Moving semantic authority to the agent never grants execution authority.
- State rollback and broker/system reconciliation requirements where appropriate.

## Reference files

- [SMELLS.md](SMELLS.md) — the smell catalog with legitimate variants and false-positive discipline. Load before Phase 2.
- [REPORT.md](REPORT.md) — HTML report template. Load before Phase 5.
