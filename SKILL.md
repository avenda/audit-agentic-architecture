---
name: audit-agentic-architecture
description: Concise, evidence-based audit and design skill for agentic architectures. Audits codebases or PR diffs to separate legitimate safeguards and healthy explicit distillation from silent semantic drift or decorative LLMs, and produces actionable repo artifacts (Capability Contract, Decision Ownership Map, Ablation + Holdout Eval Plan).
disable-model-invocation: true
---

# Audit Agentic Architecture

Every codebase audit or PR review answers one practical question with falsifiable evidence:

> **Does this system (or change) preserve a general agent capability under explicit deterministic safety bounds — or silently encode hardcoded rules/exceptions while leaving the LLM decorative?**

Deterministic code is not a defect, and more LLM calls is not better architecture. Moving a frequent, predictable pattern into deterministic code is **healthy distillation** when done explicitly with updated ownership and generalization checks. A defect exists only when a causal chain proves **silent semantic drift**, a **decorative LLM**, or a **claimed capability with no mechanism**.

## Run Contract

1. **Read-only by default:** Never modify repository files, commit, branch, push, or run side-effecting tests/scripts/entry points. Isolated runtime checks may use dummy credentials only and must never touch persistent state or external production endpoints. Write repo artifacts only on explicit user request.
2. **Human-first Markdown by default:** Write for an engineer making fast decisions — open with an evidence-backed **Drift Snapshot chart** (exact traced site counts, never fake percentages) and a plain-language **Triage Table**, use **Before vs. After flow diagrams** + **Pros/Cons trade-offs** on every critical fix, and tuck falsification/coverage scaffolding into a collapsible `<details>` appendix (or walk through interactively step-by-step if requested). Generate the optional lean HTML report (`$TMPDIR/agentic-architecture-audit-<timestamp>.html`, fallback `/tmp`) only when requested.
3. **Never invent verification:** Static inspection caps at `Probable`; runtime traces or isolated tests are required for `Confirmed`. State missing evidence once, plainly.
4. **No vanity metrics:** Never fabricate scores like *"94% semantic ownership"*. Report concrete evidence: unseen-case behavior, unauthorized-action invariants, ablation deltas, and trace attribution.

## Evidence & Authority Model

Record three independent evidence levels per capability:

| Level | Source | Proves |
|---|---|---|
| **Declared** | contracts, ADRs, specs, prompts | intended ownership only (never soundness) |
| **Implemented** | reachable call sites, live config/flags | ownership as wired |
| **Observed** | runtime traces, isolated runs, ablation tests | actual behavior under observed conditions |

Always separate:
- **Semantic authority** (interpreting intent, resolving references, planning, choosing tools) vs. **Execution authority** (enforcing safety invariants, permissions, clamps, and performing side effects).
- **Conformance** (`violation | conforms | undocumented | not_assessed`) vs. **Suitability** (`supported | questionable | undetermined | not_assessed`).

## Choose Mode

Pick the mode that matches the user's request (or combine `audit` → `artifacts` when asked):

### Mode 1: Full Codebase Audit (`audit`)

1. **Scope & Declared Intent**
   - Use the user's target scope, or locate hot spots via `git log --oneline`.
   - Read capability contracts, ownership maps, ADRs, specs, and live runtime config/flags.
   - If docs are missing, partial, or post-hoc, load [DISCOVERY.md](DISCOVERY.md) — never default to "legitimate deterministic workflow" and never fabricate drift without requirements.
2. **Path Tracing & Smell Detection**
   - Load [SMELLS.md](SMELLS.md).
   - Trace representative paths end-to-end (`input → routing → context → decision → validator → side effect`), recording intended owner, actual owner (`agent | deterministic | agent-with-hardcoded-override | nobody | unreachable`), authority mode (`authoritative | advisory | shadow | ignored | bypassed | not reached`), and `file:line` evidence.
   - Check live config/reachability and inspect tests for assertions that freeze hardcoded behavior (drift masked by green CI).
   - Prefer fresh-context subagents (path tracers, config tracer, test tracer); run sequentially if subagents are unavailable.
3. **Falsification Pass**
   - Attack every draft finding with a separate fresh-context pass: Is the path unreachable or disabled? Is it a legitimate execution safeguard? Is it healthy explicit distillation? Is shadow mode intentional?
   - Findings survive only with the attack answered. Move killed drafts and falsification notes into the collapsible **Audit Appendix** so they prove rigor without cluttering the main findings.
4. **Decision-Ready Output**
   - Load [REPORT.md](REPORT.md). Emit the human-first Markdown Audit Report (Drift Snapshot chart → Triage Table → Before/After diagrams + Pros/Cons per fix → Starter Artifact + Recommended `AGENTS.md` Changes → collapsible Audit Appendix), or optional lean HTML when requested.

### Mode 2: PR / Diff Gate (`diff`)

Fast review of a PR, commit, or diff introducing deterministic logic, prompts, or routing changes:

1. Load [SMELLS.md](SMELLS.md) and classify every changed decision boundary as:
   - **Legitimate Safeguard** — constrains execution/safety without inventing meaning.
   - **Healthy Explicit Distillation** — moves a stable, predictable pattern to deterministic code *explicitly*, updates the Decision Ownership Map, preserves fallback for open-ended inputs, and checks unseen-case generalization.
   - **Silent Architectural Drift** — hides semantic interpretation in rules/regexes/if-else without updating ownership, degrades generalization, or leaves the LLM decorative.
2. Check whether the diff adds behavior-freezing tests that only pin known phrases while omitting unseen-case or ablation checks.
3. Load [REPORT.md](REPORT.md) and output the **PR Gate Verdict** (ready to paste as a PR review, or step-by-step if interactive).

### Mode 3: Bootstrap / Design Artifacts (`artifacts`)

Create or update the three minimal, high-leverage repo artifacts (from scratch or directly from audit findings):

1. **Capability Contract** — general capabilities the agent must solve on *unseen* inputs + non-negotiable deterministic safety invariants.
2. **Decision Ownership Map** — explicit semantic vs. execution ownership table, including which decisions must **never** be collapsed into fixed rules and the explicit rule for healthy distillation.
3. **Ablation & Holdout Eval Plan** — how to verify the LLM is not decorative (neutralize agent decision → semantic accuracy drops while safety invariants stay intact) plus an unseen-case holdout set hidden from coding agents and refreshed from production failures.
4. **Recommended `AGENTS.md` Changes** *(drop-in snippet)* — concise repo-specific guardrails pointing future coding agents to the 3 verifiable controls above (and fixing any stale `AGENTS.md` claims contradicted by code), without substituting prose for tests.

Load [REPORT.md](REPORT.md) for templates. Output ready-to-paste Markdown (or walk through interactively); write files only when explicitly requested.

## Safe Migration Principles

- Keep existing permissions and execution gates unchanged until explicitly approved.
- Independent deterministic validation stays — moving semantic authority to an agent never grants execution authority.
- Choose proportional validation (ablation, unseen-case holdout, replay, isolated sandbox, staged rollout) — these are options, not mandatory bureaucracy.
- Keep holdout sets alive by feeding real production failures into them rather than maintaining static test suites.

## Reference Files

- [SMELLS.md](SMELLS.md) — 3-way change classification (Safeguard / Healthy Distillation / Silent Drift), 12 smells with legitimate variants, and false-positive rules.
- [DISCOVERY.md](DISCOVERY.md) — undocumented / post-hoc discovery protocol, suitability comparison, and ablation/holdout experiment design.
- [REPORT.md](REPORT.md) — concise Markdown formats (Audit, PR Gate, 3 Artifacts, Interactive mode) and optional lean HTML scaffold.
